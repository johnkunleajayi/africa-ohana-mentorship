# Salesforce data model

27 November 2026. Proposed logical schema only: no objects, fields, validation rules or metadata created. Read [security](SECURITY_AND_ACCESS_MODEL.md) before implementing relationships. Names below are indicative API names. Standard Salesforce record IDs replace the former UUID/database proposal.

## Identity and modelling conventions

Use standard **Account** for the legitimate contact grouping, **Contact** for a person and **User** for login identity (`User.ContactId` for external users). One participant is one Contact; mentor and mentee are capabilities of that same person, not duplicate Contacts/Users. Internal staff normally have User records without external Contact linkage and are assigned through Programme_Staff__c. Use standard Permission Sets/Groups and Custom Permissions for feature capabilities, not business roles encoded in Salesforce role hierarchy. `Scoped_Role__c` represents multiple domain roles. Do not adopt Person Accounts or a single giant community Account without assessing existing-org conventions, implicit sharing and skew. Do not silently convert an existing org's Account model.

Standard Task may support internal review reminders; it is not the source of truth for sessions. Standard Event is an optional later calendar mirror, not a replacement for confidentiality-aware Session__c. Standard Files are optional restricted evidence attachments; ContentDocumentLink visibility and download access require separate tests. Do not use Opportunity/Case as generic mentorship containers. Case is not selected for safeguarding because existing service sharing could leak reports.

`L!` = required lookup, deletion restricted and no cascade unless explicitly noted; `L?` = optional lookup; `MD!` = master-detail, inherited ownership/sharing and cascade deletion. Multiple required lookups form junctions where independent ownership/privacy matters. No child receives access merely because a lookup target is readable. Parent and child retention must be reconciled before any MD cascade. Default ownership codes: **O** internal programme operations owner (distributed across staff, not one giant owner); **G** restricted governance owner; **S** restricted system-service owner; **I** inherited via MD. External users are not owners of business records in this baseline. Owner transfer is operational, not a change of participant identity.

Every business object has standard Created/Modified fields; protected transition fields include actor, reason, policy version, expected version and timestamps where applicable. Unique text keys are computed server-side, restricted from client writes and marked Unique (External ID only where upsert is needed). Record types/picklists are not security boundaries. Amounts of health/identity evidence are minimised; age eligibility initially uses an approved adult attestation method rather than retaining identity documents.

## Proposed custom objects (34)

Access column: **E** external users need some direct or service-mediated use; **P** public subset; **I** internal automation/staff only. These flags are a licensing inventory, not access grants. Even I objects used on behalf of an external user require vendor entitlement review. No 10-object licence fit is assumed.

| Object | Key fields and relationships | Owner / access | Lifecycle or integrity |
|---|---|---|---|
| Participant__c | Contact L!; unique ContactKey; status; preferred timezone; adult attestation date/method | O / E | Pending, Active, Suspended, Closed; identity lookup immutable |
| Mentor_Profile__c | Participant L! unique; approval status; global capacity; professional summary | O / E | Draft, UnderReview, Approved, Suspended, Rejected; capacity nonnegative integer |
| Mentee_Profile__c | Participant L! unique; career stage; aspirations | O / E | Draft, Ready, Inactive; private by default |
| Taxonomy_Term__c | unique Kind+Code; Kind Skill/Interest/Language; label; active flag | O / E | Active/Retired; language codes stable; no multi-select picklist lists |
| Participant_Tag__c | Participant MD!; Term L!; level; verified-by/date where relevant; unique Participant+Term | I / E | Asserted/Verified/Retired; level only for applicable term kind |
| Availability__c | Participant MD!; weekday/local start/end; IANA timezone; effective dates, exception dates as separate rows | I / E | Active/Inactive; valid intervals; no sensitive calendar descriptions |
| Programme__c | model Cohort/Continuous; duration; enrolment dates; adult/eligibility policy; approval setting; status; public summary | O / E,P | Draft, Published, Open, Paused, Closed, Archived; guest FLS only public summary fields |
| Cohort__c | Programme L!; start/end; enrolment dates; places; status | O / E | Planned, Open, Running, Completed, Cancelled; dates within programme policy |
| Enrollment__c | Participant L!; Programme L!; Cohort L?; role Mentor/Mentee; eligibility state/evidence summary; unique scope+participant+role | O / E | Submitted, EligibilityReview, Eligible, Ineligible, Enrolled, Withdrawn, Completed; cohort required only for cohort model |
| Programme_Mentor__c | MentorProfile L!; Programme L!; optional cap; approval/eligibility; unique mentor+programme | O / E | Pending, Eligible, Suspended, Closed; cap null means global only; 0 means no slots |
| Eligibility_Rule__c | Programme L!; version; criterion type/operator/value; ordinal; effective dates | O / I | Draft, Active, Retired; whitelisted operators, immutable published version; not executable code |
| Mentor_Application__c | MentorProfile L!; submitted evidence summary; reviewer User L?; decision/reason | O / E | Draft, Submitted, InReview, NeedsInformation, Approved, Rejected, Withdrawn; immutable submitted version; resubmission new version |
| Public_Mentor__c | MentorProfile L! private FLS; unique public slug; approved biography, expertise/language labels, photo reference; publish state/consent version | O / E,P | Hidden/Published; explicit allowlist projection, never contact details; no guest source lookups |
| Match_Request__c | Programme L!; Cohort L?; Mentee Participant L!; preferred MentorProfile L?; source; unique open scope key | O / E | Submitted, Reviewing, Proposed, Fulfilled, Declined, Withdrawn, Expired; mentee derived from actor |
| Match_Candidate__c | Request L!; MentorProfile L!; score/components/reason codes; rule/input versions; rank | O / I | Suggested, Dismissed, Selected, Stale; unique request+mentor+run; no private candidate data in portal |
| Assignment__c | Request L?; Programme L!; Cohort L?; Mentor Participant L!; Mentee Participant L!; reservation expiry; acceptance/approval summary; open-pair key | O / E | Reserved, AwaitingAcceptance, AwaitingApproval, Active, Paused, Completed, Declined, Cancelled, Expired; summary flags derived from evidence |
| Agreement_Version__c | document type; scope; version; approved text/file hash; publication/effective dates | G / E | Draft, Published, Retired; published text immutable; use for terms, mentorship and directory consent |
| Agreement__c | Version L!; Assignment L? or Enrollment L? or Participant L?; required purpose; status | O / E | Presented, Accepted, Superseded, Withdrawn; exactly one scope populated; new version creates new instance |
| Acceptance__c | Agreement L!; Participant L!; accepted timestamp/version hash; action Accept/Withdraw; unique event key | G / E | Immutable event; withdrawals append records, never rewrite history; acceptor must be party to scope |
| Session__c | Assignment L!; UTC start/end; display timezone; state; provider; restricted join URL; provider reference; unique command key | O / E | Proposed, Confirmed, ProviderPending, Scheduled, Completed, Cancelled, NoShow, ProviderFailed; cannot overlap active occupancy |
| Session_Attendee__c | Session MD!; Participant L!; attendance; response; unique session+participant | I / E | Invited, Accepted, Declined, Attended, Absent; baseline exactly assignment parties; inherits session privacy |
| Career_Plan__c | Mentee Participant L!; Assignment L?; title; review date; version | O / E | Draft, Active, Completed, Archived; no broad programme-wide note access |
| Goal__c | Plan L!; target Term L? (Skill); description; due date; progress; visibility Shared/Self | O / E | Proposed, Active, Achieved, Deferred, Cancelled; 0–100 progress; separate sharing for Self goals |
| Goal_Update__c | Goal MD!; author Participant L!; date; progress delta; evidence summary | I / E | Append-only entries; correction is new entry; inherits the Goal's visibility |
| Feedback__c | Assignment L!; Session L?; author Participant L!; target party; questionnaire version; rating/text; visibility | G / E | Draft, Submitted, Reviewed; submitted immutable; counterpart never implicitly sees raw feedback |
| Outcome__c | Enrollment L!; Assignment L?; outcome type/date; measure; evidence source; verified flag | O / E | Reported, Verified, Withdrawn; public reports only approved aggregates |
| Programme_Staff__c | Programme L!; User L!; coordinator/lead role; effective dates | O / I | Active/Revoked; unique programme+user+role active key; not a grant to safeguarding |
| Scoped_Role__c | User L!; Participant L?; Programme L?; Role Mentor/Mentee/Coordinator/Admin/Safeguarding; scope key; effective dates | S / I | Active/Revoked; no external self-edit; standard role hierarchy is separate |
| Audit_Event__c | resource type/ID reference; actor User L?; action; before/after state; reason; correlation; policy version | G / I | Append-only operationally; no secret/free-text note bodies; defined retention/legal holds |
| Notification__c | Recipient Participant L!; category; safe text; resource reference; read date | O / E | Unread/Read/Archived; recipient-only, not inherited from relationship |
| Delivery_Intent__c | notification/session reference; purpose; recipient reference; unique dedupe key; attempt/next date; safe result | S / I | Pending, Claimed, Sent, RetryDue, Failed, Ambiguous, Cancelled; durable outbox/work ledger |
| Safeguarding_Case__c | reporter Participant L?; Assignment L?; restricted report and triage; assigned responder User L?; hold flag | G / E via submit only | Reported, Triaged, Investigating, Resolved, Closed; external submission only, no raw case browsing |
| Private_Note__c | author User L!; Assignment L? or Participant L?; purpose/type; text; retention | G / E for own note only | Draft/Final/Archived; no automatic counterpart/coordinator access; regulated case notes stay in safeguarding |
| Provisioning_Request__c | correlation; hashed dedupe reference; Contact L?; requested site/role; identity-provider subject reference; failure code | S / I | Received, ContactReady, UserPending, Active, Failed, ManualReview; no password/OAuth tokens; temporary retention |

The table contains **34 custom objects: 27 with some external use (E), seven internal-only (I)**. No individual is automatically granted all 27. Use the persona entitlement register in EXPERIENCE_CLOUD_ARCHITECTURE to validate the final permission-set union. Every direct and service-mediated API-access path must be counted with Salesforce before licence selection.

## Relationships and sharing consequences

```mermaid
erDiagram
  Account ||--o{ Contact : groups
  Contact ||--o| Participant : identifies
  Participant ||--o| Mentor_Profile : mentor
  Participant ||--o| Mentee_Profile : mentee
  Participant ||--o{ Enrollment : joins
  Programme ||--o{ Enrollment : admits
  Programme ||--o{ Cohort : contains
  Mentor_Profile ||--o{ Programme_Mentor : eligible_for
  Programme ||--o{ Programme_Mentor : approves
  Match_Request ||--o{ Assignment : proposes
  Assignment ||--o{ Session : schedules
  Assignment ||--o{ Agreement : requires
  Agreement ||--o{ Acceptance : records
  Career_Plan ||--o{ Goal : contains
```

Diagram shows selected cardinalities, not metadata relationship types. Assignments have two distinct participant lookups; no cascading master-detail link from a public programme or profile to confidential assignments. Goal uses lookup to Plan because self-only goals need separate sharing. Session_Attendee inherits Session access; Participant_Tag/Availability inherit Participant self-access; Goal_Update inherits Goal. Feedback, Acceptance, audit, safeguarding and notes deliberately keep independent ownership to prevent parent-based disclosure. Required lookup delete restrictions preserve integrity until an authorised retention process explicitly handles dependants. Disable custom-object hierarchy access where supported and appropriate (particularly private note/feedback/governance objects); verify inherited and implicit standard-object access in the org.

## Declarative validations versus Apex invariants

Validation rules: end after start; nonnegative integer capacity; rating/progress ranges; required reason for rejection/suspension; correct cohort model; reasonable effective dates; complete published public profile. Cross-object formulas may validate a selected parent's scalar fields but cannot safely enforce cross-row capacity, overlapping intervals, aggregate uniqueness or permissions. Apex validates those under locks, on all create/update/delete/undelete paths, including import and privileged internal edits. Before-insert/update triggers compute deterministic unique keys and reject identity/parent reparenting; lifecycle transitions go through named services. No free-form transition status editing through Flow or generic APIs.

Open-pair uniqueness is a service-maintained unique text field: nonterminal Assignment gets canonical programme+cohort/continuous-scope+mentor+mentee; terminal records clear it. Same scheme for open requests; historical immutable event key remains separate. Requiredness must prevent accidental blank-key bypass. Record version increments reject stale commands. Logical keys use canonical Salesforce IDs and explicit separators; client-supplied IDs are never trusted as identity.

Enrollment.Cohort.Programme must equal Enrollment.Programme; request/assignment/enrolment parties must be eligible for the same scope; self-mentoring prohibited; one request may have historical proposals but only one live assignment unless programme policy explicitly permits otherwise. Scope migration creates a new record rather than rewriting history. Accepted agreements require both current party events and any newly mandated version before activation; withdrawal triggers a separately defined pause/closure process, not deletion of consent evidence.

No PostgreSQL exclusion/check constraints or cross-row UNIQUE syntax exists in this design. Capacity and overlap protection are Apex protocols plus unique fields and trigger guards, with real concurrent transaction tests later. Soft deletion/archive is normal; retention deletion requires explicit approval policy, legal-hold checks, dependent-record and Files processing, and audit evidence.

## Deliberate denormalisation

Public_Mentor is an allowlisted publication projection; Assignment acceptance summaries, report counts and matching reason snapshots are derived, not independent authorities. Snapshot policy versions preserve explainability; never recompute historical decisions silently. Capacity availability shown in discovery is advisory. Reserved/active Assignment rows are the capacity authority, counted only after locking the mentor mutex. A scheduled reconciliation detects drift in projections/shares/delivery and corrects safely; it does not replace synchronous permission or capacity enforcement.
