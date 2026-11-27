# Architecture review — Milestone 00

12 November 2026. Design review only: no frameworks, database, API, infrastructure or application code implemented. Approved stack is retained. Findings are architectural recommendations, not runtime validation. Dependency versions and service limits must be selected and rechecked when implementation is authorised.

## Decision

**Approved and suitable:** Next.js, React, TypeScript, Tailwind and an accessible themed component system; Python, Django and DRF as a modular monolith; PostgreSQL through Django ORM; Celery with a potential hosted Redis broker. Frontend and backend independently deployable. One backend transaction boundary simplifies capacity, matching and audit consistency; microservices would introduce premature operational overhead.

Proposed trust flow: browser → Next.js delivery layer → Django session/API boundary → domain services → PostgreSQL. Jobs leave the database through a durable outbox → dispatcher → Celery → provider adapters. Public directory uses an explicit public projection. OAuth credentials and provider tokens remain server-side. Whether Next.js acts as a thin same-origin proxy or uses a separate backend origin requires clarification; Django remains the session and permission authority either way.

## Findings

| Area | Classification | Decision, risk and future validation |
|---|---|---|
| 1. Modular monolith | Approved and suitable | Small domain modules with explicit service entry points. Keep one database and deployment unit for backend; do not introduce cross-service transactions. |
| 2. Django/DRF boundaries | Approved and suitable | DRF handles parsing/serialization and transport permission gates; domain services own transitions and atomic writes. Query services scope reads. Avoid fat viewsets, signals for critical business rules and generic CRUD for state changes. |
| 3. PostgreSQL integrity | Approved and suitable | UUID identities, foreign keys, non-null/unique/check constraints and explicit transition rules. UUIDs are not access controls. Validate every invariant under real PostgreSQL before release; application validation alone is insufficient. [P1] |
| 4. Mentor capacity | Potential architectural risk | Concurrent requests must reserve capacity in the same transaction as matching state. Lock the common mentor capacity authority, then programme authority in deterministic order; re-read counts/limits and check both global and programme limits before reserving. All writers, expiries, reductions and coordinator paths follow the same service. [D1] |
| 5. Scheduling | Potential architectural risk | Persist UTC instants plus original IANA timezone; use half-open intervals and explicit DST ambiguity handling. Prevent overlap for each participating account, including when one account has both roles, via future PostgreSQL exclusion constraints on reserving occupancy. Provider calendars are advisory and require reconciliation; do not promise absence of external conflicts. [P1] |
| 6. Scoped roles/resource permissions | Potential architectural risk | Multiple roles per account, scoped by programme/cohort/relationship; deny by default. DRF object checks alone do not cover list filtering or creation. Apply explicit queryset scoping and creation/service checks, including exports, search, bulk operations and async jobs. [D2] |
| 7. Privacy/sensitive isolation | Requires clarification | Separate public professional projections, private contact details, participant records and safeguarding cases. Define retention, deletion exceptions, data residency, report visibility and safeguarding access with accountable owners before implementation. |
| 8. Authentication | Approved and suitable | Google sign-in plus verified email with server-side sessions, secure/HttpOnly cookies, CSRF protection, session rotation/revocation and rate limits. Google proves identity, not mentor eligibility. Administrative MFA includes enrolment/recovery policy; providers/packages remain unselected. |
| 9. Integration boundaries | Approved and suitable | Meet, Teams, Zoom and email adapters with least-privilege OAuth scopes, encrypted token storage, webhook authentication, timeouts and per-operation idempotency. User-supplied external links must be distinguished from API-created meetings. No native video. Salesforce remains optional future scope. |
| 10. Background reliability | Potential architectural risk | Celery is not exactly-once delivery. Use durable outbox, deduplication keys, bounded exponential retries/jitter, timeouts, failed-job review and reconciliation. Keep sensitive content out of broker messages; pass identifiers and re-authorise at execution. [C1] |
| 11. Audit | Approved and suitable | Record actor, scope, action, resource identifier, old/new state, reason, timestamp and correlation key alongside business commit. Restrict mutation/deletion and viewing; do not log tokens, session secrets or confidential note bodies. Operational logs are separate. |
| 12. Backup/recovery | Requires clarification | Owner must set RPO/RTO, retention and restore responsibilities. Provider recovery features/free limits are not a tested backup strategy. Plan encrypted exports where authorised, isolated restore drills and integration-secret recovery without production notification replay. |
| 13. Scalability | Recommended future enhancement | Start with indexed scoped queries, bounded pagination, query budgets and background exports. Stateless web scaling and independently scaled workers later; caching cannot become the capacity or authorisation authority. No capacity benchmark is claimed. |
| 14. Accessibility | Approved and suitable | WCAG 2.2 AA gates apply to UI, authentication, scheduling and generated reports; component semantics and manual assistive-technology testing required. Brand tokens alone do not satisfy accessibility. [W1] |
| 15. Deployment feasibility | Potential architectural risk | Separate Next.js and Django services plus eventual Linux worker hosting is feasible conceptually. Celery does not support native Windows; a hosted Redis broker alone does not solve worker execution. Evaluate an authorised remote Linux development/staging worker later, without Docker or local Redis. No hosting provider selected or provisioned. [C2] |
| 16. Cost efficiency | Requires clarification | Neon is approved for development when implementation begins, subject to then-current free limits. Check storage, compute, cold starts, connections, restore retention and region. Hosted Redis must support the required broker commands/TLS, not merely an HTTP API; check request/connection limits, worker costs and email/provider quotas. No cost-free production guarantee. [N1] |

## Proposed module responsibilities

This is a conceptual ownership map, not database models or scaffold instructions.

| Domain | Owns |
|---|---|
| Identity/access | Account verification, external identity links, sessions and scoped role grants |
| Programmes | Cohort/continuous policies, enrolment windows, duration and eligibility rules |
| Mentor verification | Applications, evidence access and coordinator approval/revocation |
| Profiles/discovery | Consented professional directory projection and search |
| Matching | Requests, participant acceptances, optional coordinator approval and reservations |
| Agreements/consent | Versioned terms, acceptance records and required-consent checks |
| Scheduling | Participant occupancy, session lifecycle and provider operations |
| Development/progress | Career plans, goals and participant-scoped progress |
| Communications | Notification preferences, durable delivery intents and feedback routing |
| Governance/reporting | Restricted safeguarding workflow, audit access and privacy-aware aggregates |

Use feature modules in the frontend (discovery, programmes, mentorships, sessions, progress, administration) and small shared primitives. UI hiding is not authorisation. Server-rendered and cached content must obey the same visibility policy; private data must not enter public caches or browser storage by default.

## Confirmed operating policies preserved

- Hybrid structured cohorts and continuous one-to-one mentorship.
- Verified mentor applications reviewed/approved by coordinators, separate from ordinary registration. Only approved, eligible mentors appear publicly; private contact information stays protected.
- Open mentee registration for adults 18+, with programme-specific eligibility. Age attestation/verification method and retention are pending; do not collect identity documents by default.
- Mentee requests and coordinator matches both require participant acceptance. Coordinator approval is programme-configurable.
- Global mentor limits with optional programme limits; transaction-safe reservations. Clarify whether the programme limit is an additional cap (recommended) or intended override before implementing; do not silently change policy.
- Configurable cohort duration, enrolment periods, eligibility and capacity.
- External Google Meet, Teams or Zoom; no native video in the initial release.
- Multiple scoped roles, resource-level checks, confidential mentorship records, versioned consent, audit trails, safeguarding and privacy-aware reporting.

## Concurrency and lifecycle decisions needed

Recommended future reservation semantics: a submitted request does not consume a slot indefinitely; a successful match proposal creates a time-limited reservation only through the locking service. Activation requires both participants, mandatory current consent and programme-required coordinator approval. Reservation expiry, rejection, cancellation and activation each have one idempotent transition; conversion to active must not double-count capacity. Proposed reservation duration and the exact point of reservation require product approval. Limits reduced below existing commitments must block new reservations rather than silently terminate relationships. Approval revocation must immediately remove directory visibility; treatment of active mentorships needs a safeguarding policy.

The common mentor lock serialises global capacity checks across programmes; a programme-only lock would leave a race. Conditional uniqueness prevents duplicate active requests/relationships under the eventual chosen policy. Consistent lock order and bounded deadlock retries matter. Session creation/rescheduling reserves all participant occupancy transactionally before external creation; on provider failure expose pending/failed state and compensate deliberately. Never hold a database transaction open during remote HTTP calls.

## Permissions baseline (proposed detail)

Anonymous: approved public directory fields only. Mentee/mentor: own account plus authorised relationship content; counterpart private contact fields only through explicitly approved consent rules. Coordinators: assigned programme operational records, not blanket access to confidential notes. Leadership: privacy-aware aggregates and authorised operational summaries. Administrators: role/configuration authority with MFA; no automatic entitlement to every confidential note. Safeguarding responders: separately granted case scope and audited access. Clarify joint/shared versus private notes before record design. Test horizontal and vertical access denial and revoked membership across direct IDs, lists, exports and background tasks.

## Security, deployment and operational follow-through

Use same-site origins where practical; if origins differ, explicitly validate credentialed CORS, cookie SameSite/domain and CSRF origin configuration. Prevent account takeover through email-based auto-linking: verify identity and require secure linking flows. Decide verified-email magic link versus password method, recovery, expiry and MFA recovery. Do not store browser bearer tokens as an alternative to the approved session design. Establish content sanitisation, upload restrictions if later introduced and log redaction.

Neon connection pooling requires a deliberate Django connection strategy and review of transaction-pool limitations; use direct administrative connections for migrations when appropriate, and explicit TLS. No credentials, database or connection tests exist now. Separate development/staging/production data and secrets; use synthetic fixtures, never production participant records in development. Future CI gates: domain tests, real-PostgreSQL concurrent capacity/scheduling tests, role/relationship matrix, provider contract tests, idempotency/recovery tests and accessibility checks. Release/rollback and backward-compatible migrations must be reviewed later; no CI or deployment configuration created here.

## Open decisions before relevant implementation

Product owner: reservation timing/TTL, programme/global cap interaction, eligibility proof, invitation expiry, coordinator approval changes, continuous mentorship closure and time buffers. Governance owner: public field consent, note visibility, retention/deletion, safeguarding escalation and reporting minimum-group thresholds. Technical owner: frontend/backend origin model, supported package versions, worker environment, hosted-broker compatibility and budget. Operations owner: RPO/RTO, region, restore drill and incident response ownership. These are future gates, not permission to implement now.

## Primary technical sources

- D1: https://docs.djangoproject.com/en/5.2/topics/db/transactions/ — transaction boundaries and commit callbacks; referenced version is evidence, not a selected project version.
- D2: https://www.django-rest-framework.org/api-guide/permissions/ — object-level/list/create limitations.
- P1: https://www.postgresql.org/docs/current/ddl-constraints.html — constraints including exclusion constraints; exact future extension availability must be verified.
- C1: https://docs.celeryq.dev/en/stable/userguide/tasks.html — idempotency, acknowledgement and retry behaviour.
- C2: https://docs.celeryq.dev/en/stable/getting-started/introduction.html — worker model and platform support. Native Windows is unsupported; no stack substitution is proposed.
- N1: https://neon.com/docs/connect/connection-pooling — pooling considerations; no current pricing/free allowance is asserted.
- W1: https://www.w3.org/TR/WCAG22/ — accessibility target.

Stop at Milestone 00. Implementation, installs, cloud resources, deployment and Git publication require the user's later authorisation.
