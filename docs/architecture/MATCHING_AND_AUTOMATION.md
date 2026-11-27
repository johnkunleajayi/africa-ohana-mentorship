# Matching and automation

27 November 2026. Design only; no Flow, Apex, triggers, LWC or tests implemented. All entry points must follow [security policy](SECURITY_AND_ACCESS_MODEL.md). Deterministic, explainable matching is the baseline; no AI or external ranking service.

## Matching contract

Inputs: actor-derived mentee, programme/cohort, request, versioned preferences and policy. Hard filters run **before** ranking: active adult participant; current mentee eligibility/enrolment; approved, nonsuspended mentor with eligible Programme_Mentor and programme/cohort participation where required; no self-match; no duplicate live pair; open enrolment/matching window; required language/skills; minimum compatible availability; capacity plausibly available. Eligibility exceptions need an authorised coordinator decision/reason, not an algorithm silently overriding policy. Recheck all hard filters at reservation and activation.

Normalised taxonomy terms represent skills, interests and languages; Mentee_Profile aspirations and Career_Plan/Goal target skills provide career objectives. Availability is explicit recurring local windows/effective dates with IANA timezone and exceptions, expanded over the programme's proposed future scheduling horizon (initial proposal 4 weeks). Handle DST gaps/ambiguities explicitly; an overlap of declared windows is not a claim about external calendars. No inferred sensitive traits or demographic ranking.

Proposed scoring policy (product owner approval required):

| Dimension | Weight | Deterministic rule |
|---|---:|---|
| Requested skills | 35 | Weighted requested-term coverage, with declared/verified proficiency threshold; no requested skills → not applicable |
| Career goals | 25 | Target-skill coverage and curated career-stage compatibility map; no NLP/AI interpretation of private prose |
| Interests | 10 | Jaccard overlap of explicitly selected interest terms |
| Availability | 20 | Compatible minutes / requested minimum, capped at 1, using the same expansion horizon |
| Language preferences | 10 | Preferred-language overlap; mandatory shared language is already a hard filter |

Score = 100 × sum(weight × component[0..1]) / sum(applicable weights). Missing required information fails the hard filter; missing optional preferences are excluded and explained, not guessed. If no dimension is applicable, show insufficient-preference state for coordinator assistance rather than a fabricated score. Capacity is a gate and tie-breaker, not a way to prefer overcommitted mentors. Ties: score descending, lower utilisation ratio, earliest eligible approval timestamp, canonical mentor ID. Store rule version, input snapshot references, component values and reason codes with Match_Candidate; no hidden random ordering. Exclude expired results when preferences, approval or policy changes. Candidate lists are advisory and time-stamped, never reservations.

Return authorised public/professional summaries and plain-language explanations such as skill coverage and overlapping time windows. Do not reveal other mentees, exact private schedules, protected eligibility evidence or internal rejection rationale. Mentee search may filter visible skills/language; coordinator matching uses the same algorithm and may override suggestions with a documented reason while retaining all hard gates. No automated assignment without both participants' acceptance.

## Flow versus Apex responsibilities

| Process | Flow role | Apex authority |
|---|---|---|
| Onboarding/profile | Screen guidance, noncritical field completeness, user notifications | Identity linkage/provisioning boundary, protected fields, role grants, validation |
| Mentor approval | Assigned review UI/routing, information requests, reminders | Reviewer scope, guarded approval/revocation, public projection and access changes |
| Eligibility | Simple user guidance; display versioned rule result | Rule evaluation, exception authority and final enrolment/capacity decision |
| Discovery/matching | Launch recommendation/review journey | Bulk selectors, hard filters, scoring, privacy-safe explanation |
| Request/proposal/acceptance | Screens capture intent and reasons | Atomic reservation, idempotency, role/party checks and state machine |
| Agreements | Present accessible version and confirmation | Immutable version binding and acceptance evidence; activation guards |
| Sessions | Collect proposed time/provider, reminders | UTC/overlap checks, authorised participants and provider saga |
| Goals/progress | Guided edits/reminders and noncritical simple derivations | Record scope, private/shared distinction and invariant guards |
| Notifications/reporting | Simple alerts and safe status messages | Durable intent, dedupe/retries, restricted aggregate selectors |
| Retention/sharing | Admin-reviewed launch/review screens | Legal-hold/retention processing, share reconciliation and privileged audit |

Choose one primary record-triggered orchestration entry per object. Critical Assignment/Session/Acceptance records use small Apex trigger handlers and domain services; avoid a second Flow state machine on the same objects. Simple before-save Flow may derive noncritical fields on low-complexity records only with documented trigger order. After-save notifications must not duplicate outbox intents. Salesforce's [record-triggered automation guide](https://architect.salesforce.com/docs/architect/decision-guides/guide/record-triggered) supports deliberate orchestration choice. Flow fault paths must surface safe error references and stop/rollback critical operations, not leave partial success hidden.

## Proposed command interfaces

Names are contracts, not code: `submitMentorApplication`, `decideMentorApplication`, `evaluateEnrollment`, `submitMatchRequest`, `suggestCandidates`, `proposeAssignment`, `respondToAssignment`, `approveAssignment`, `acceptAgreement`, `transitionAssignment`, `scheduleSession`, `rescheduleSession`, `recordProgress`, `submitFeedback`. Input contains target, intent, expected record version and command key—not actor/role/owner authority. Each returns safe state/version and field-level recoverable errors. Existing successful command replay returns the same result only to an authorised actor; reuse with a different payload fails. Canonical request fingerprint and command key are bound to actor+scope+operation. Bulk invocables accept collections and return aligned per-input outcomes, with each multi-record business unit all-or-nothing.

## Capacity and assignment transaction

Proposed reservation policy: create a time-limited reservation when a proposal is issued, not merely when searching/submitting a request. Proposed TTL 72 hours; pending product approval. Reserved/AwaitingAcceptance/AwaitingApproval consume one slot; Active and Paused also consume one until explicit closure. Reservation expiry/rejection releases it. Cohort duration is configured per programme, not a code constant. Global and optional programme limits are additional caps; a null programme cap falls back to global only. Whether programmes permit multiple active mentors per mentee remains a policy gate (default proposal: one per scope).

1. Authorise actor and scope; validate command identity/version. Resolve canonical mentor and mentee Participants. Lock existing Participant rows for all affected parties as the shared mutex for both capacity and scheduling. Every writer uses this same authority, including imports, coordinator actions, expiry, cancellations and capacity edits. A missing mutex fails closed; do not lock a query returning zero Assignment rows and assume protection.
2. Lock relevant programme/cohort enrolment-capacity authority when enrolling/reserving cohort places, and affected existing assignment/request rows as required. All services acquire object groups in the same sequence. Locking-query SOQL does not support `ORDER BY`; do not implement a fictitious sorted locking query. Keep transactions small, use set-based lock acquisition, and test contention/deadlocks rather than promise deterministic database lock order.
3. After locks, query fresh nonterminal Assignment rows and relevant programme policy/eligibility. Count reserved plus active/paused commitments globally and in the programme. Expired reservations are transitioned/released under the same locks before counting; delayed scheduled cleanup cannot cause overbooking. Verify programme/cohort enrollment/place constraints in their own authoritative service. Reject if either limit is reached or mentor approval changed.
4. Insert/update Assignment, unique live-pair and command keys, request state, audit and durable notification intents as one transaction. Apex uniqueness guards duplicate commands/pairs even when requests collide. Do not catch and swallow a critical error after partial DML; roll back the entire command unit using a savepoint/transaction boundary. Notification/provider calls never occur here.
5. Each participant responds for themselves; coordinator cannot forge acceptance. Activation rechecks both acceptances, current agreement evidence, programme-required approval, current mentor/mentee eligibility and existing reservation. Converting reservation to Active does not add another slot. Final approval recheck happens even if a recommendation or earlier response passed.

Lowering capacity below commitments blocks new reservations and surfaces an operational warning; it does not terminate relationships. Revocation hides public discovery immediately and denies new proposals; policy for pausing existing mentorships requires governance approval. Terminal states release once; duplicate expiry/cancel commands are idempotent. A failed transaction releases no partial records or slots. Record counters, if later introduced, are derived/reconciled only, not a second authority.

[Apex locking documentation](https://developer.salesforce.com/docs/atlas.en-us.apexcode.meta/apexref/langCon_apex_locking_statements.htm) describes `FOR UPDATE`, timeout behaviour and release on callouts. Handle contention with a recoverable busy response; retries are bounded, in separate transactions, with the same command key. Do not spin/sleep or perform one query per record to force locks. Parent locks and implicit sharing locks need load testing; avoid a global singleton lock/giant Account that serialises the whole programme.

## Scheduling and provider boundaries

Store UTC start/end and the selected IANA timezone; enforce half-open overlap (`existing.start < new.end AND existing.end > new.start`) for both Participants across all active assignments. Lock those Participant mutex rows first, then query all reserving sessions (Proposed only if policy says so; baseline Confirmed/ProviderPending/Scheduled). Check both parties and permitted buffers before save; recheck on reschedule, cancellation and admin imports. Session_Attendee rows do not bypass the shared mutex. Salesforce has no PostgreSQL exclusion constraint to substitute for this protocol. Initial scope is two mentorship parties; future group sessions require a new lock/entitlement design review.

Meeting links initially entered by authorised coordinators/parties must use HTTPS and approved provider hostnames, safe URL handling and private FLS; a URL does not prove ownership or calendar availability. Later API-created meetings use Named/External Credentials, least-privilege provider principals and consented minimal payloads. External calendar conflicts are a separate advisory check and can change after booking; describe pending/failure states honestly.

Commit Session + Delivery_Intent first. A later worker calls the provider with a stable external idempotency key where supported, then records provider ID/result. Do not make a callout while holding capacity/scheduling locks or after uncommitted DML. Claim/lease work in one transaction and dispatch execution in another; callout transaction checks current safe state, performs callout before its result DML, then re-locks/reconciles returned generation/version. If cancellation/reschedule raced with provider creation, issue a compensating cancellation/update through a new intent; do not resurrect the stale booking.

## Durable notifications and recovery

Notification is the participant inbox record; Delivery_Intent is the internal work ledger. Apex Queueable handles bounded asynchronous units, Scheduled Apex sweeps retry/expiry work, Batch Apex only for measured larger jobs. Use platform events only as optional wake-ups, not the sole source of durable truth. No Celery/Redis or external worker service.

Delivery unique key includes purpose+resource version+recipient+channel. Worker verifies lease/state, limits attempts (proposal: 5), records safe error category and NextAttemptAt, uses backoff/jitter and respects org async/email/callout limits. Expired leases are reconciled. Provider rejection may retry; ambiguous timeout after success becomes Ambiguous, reconciles using provider reference/key, and is not blindly resent. Email exactly-once delivery cannot be guaranteed; retain durable inbox and communicate duplicates risk. Authorship/consent/revocation is rechecked where relevant before sending; preference changes cancel optional messages. Never include private feedback, notes, evidence or join links in broad email summaries.

Monitor pending age, lock conflicts, failed/ambiguous work, share/publication drift and jobs skipped due to limits. Recovery actions are authorised and audited; failed business transactions cannot reliably write an audit record inside the rolled-back transaction, so use a safe separate operational failure channel with no sensitive payload. Select and validate available monitoring features later; no paid add-ons assumed.

## Bulkification and test gates

Selectors load sets/maps once per phase; no SOQL/DML/callouts inside per-record loops. Bound recommendation candidates and paginate; avoid full-directory pairwise matching. Invocable collections preserve input correlation, reject unauthorised mixed scopes and group locks/work without one unbounded transaction. No static single recursion Boolean that skips valid records; use explicit changed fields and transaction-scoped processed-command sets. Trigger guards cover direct DML, delete/undelete, reparenting and status tampering. Limit handling must preserve invariants, not silently skip records.

Future tests: single and 200-record bulk import; skill/language/goal scoring fixtures, ties and missing preferences; changed eligibility after recommendation; global cap race across two programmes; cap 0/null and capacity reduction; simultaneous final-slot proposals; duplicate command/payload mismatch; final accept versus expiry; both-role self-match; consent withdrawal; coordinator spoof; shared/self Goal isolation; DST and adjacent/overlapping sessions; provider timeout/success-then-crash/cancel race; mixed-DML provisioning failure; stale shares and owner transfer; queue lease expiry and duplicate delivery; all governor budgets.

Apex tests use isolated data, no `SeeAllData` dependency, callout mocks, `Test.startTest/stopTest`, and `System.runAs` plus explicit CRUD/FLS/user-mode assertions. Flow tests cover paths and faults; LWC tests cover rendering/a11y semantics and command errors. Assert invariants and denial, not just coverage. Concurrency must also be proven with genuinely separate simultaneous transactions in an authorised sandbox; sequential unit tests cannot establish race safety. [Deployment testing guidance](https://developer.salesforce.com/docs/platform/sfdx-dev/guide/sfdx-dev-testing.html) documents the 75% aggregate Apex minimum; target meaningful branch/negative/bulk coverage and verify the selected deployment test level separately. No tests have run against Salesforce in 00B.
