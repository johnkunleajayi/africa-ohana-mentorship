# Security and access model

27 November 2026. Proposed controls; org-specific tests remain mandatory. External access is licence-gated, not inferred from the Experience Cloud brand. Read the [licensing gate](EXPERIENCE_CLOUD_ARCHITECTURE.md) and [data model](SALESFORCE_DATA_MODEL.md).

## Enforcement layers

1. Salesforce identity/session, active site membership and supported external licence.
2. Minimal profile plus additive Permission Sets/Groups and Custom Permissions; distinguish feature entitlement from programme/relationship scope.
3. CRUD/FLS and Salesforce record visibility. Baseline internal/external OWD Private on confidential custom objects, with controlled parent inheritance only on the four documented MD relationships.
4. Domain policy: current role, actor identity, assigned programme, participating relationship, record state, consent and eligibility. Sharing alone cannot express every operation.
5. Audited state transition and controlled response DTO. No raw sObject serialization of private data.

LWC menu hiding, Experience audiences, record types, guessed IDs and URL paths are not security. Never grant View All/Modify All business objects or Modify All Data to external users or ordinary coordinators. Administrative users remain trusted privileged actors; privacy from a full Salesforce administrator cannot be guaranteed by OWD.

## Access matrix

R = minimum read; C = constrained command, not unrestricted object CRUD; E = own editable profile fields only. Unlisted access denied. Internal programme leads receive operational summaries/aggregates, not raw restricted records. A mentor/mentee union does not broaden either role beyond the relevant relationship.

| Record family | Guest | Mentee | Mentor | Assigned coordinator | Admin / safeguarding |
|---|---|---|---|---|---|
| Published programme summary, Public_Mentor | R allowlist | R | R; edit source via C | Publish/review C | Configuration C |
| Contact/Participant, private profile, tags, availability | None | Own R/E | Own R/E | Necessary operational R by scope | Scoped support; audited elevation |
| Mentor application/evidence | None | None unless also applicant | Own R/C | Assigned review R/C | Restricted review |
| Enrollment/eligibility | None | Own R/C | Own R/C | Assigned programme R/C | Controlled policy admin |
| Request/proposal/Assignment | None | Own party R/C | Named mentor R/C after proposal | Assigned programme R/C | Controlled recovery |
| Agreement version/instance/Acceptance | None except deliberately public terms text | Own scope R/C | Own scope R/C | Completion status R, not private consent evidence by default | Governance evidence R |
| Session/attendees/join URL | None | Participating relationship R/C | Participating relationship R/C | Operational status; join URL only if separately authorised | Scoped support |
| Career plan/shared Goal/updates | None | Own R/C | Assigned relationship R/C where shared | Aggregate/status only by default | Scoped governance |
| Self-only Goal/private note | None | Author/subject as explicitly defined | Own authored note only | No blanket access | Exceptional audited access |
| Raw Feedback | None | Own submission R/C | Own submission R/C | No raw text by default | Designated restricted reviewer |
| Outcome | None | Own R/C | Assigned party approved summary R | Programme verification R/C | Aggregate governance |
| Notification | None | Recipient R/C read state | Recipient R/C read state | No recipient inbox browsing | Restricted support |
| Safeguarding_Case | None | Submit C; receipt reference only | Submit C; receipt reference only | None by default | Assigned responder only |
| Audit, Delivery_Intent, provisioning, role grants | None | None | None | Relevant safe result only | Separate operations/audit permissions |

## Sharing mechanisms and licence variants

**Baseline for full product:** role/share-capable external licence with sufficient object entitlement. Use internal ownership and Apex-managed shares with custom reasons on independent custom business records. Read-only shares to both Assignment parties; grant specific writable fields only through validated commands. Session, Agreement and shared Plan/Goal have their own share propagation because lookup relationships do not inherit. Self-only Goal omits mentor share; Goal_Update inherits its Goal. Participant self-share covers MD tags/availability. Feedback/note/Acceptance/Notification are separately shared to author/acceptor/recipient only. Governance access is explicit, not inherited from assignment ownership.

Programme_Staff/Scoped_Role drive authorised grants. Use bounded programme staff groups or direct shares depending on measured volume. Broad criteria rules are acceptable only for genuinely uniform internal/public cohorts, not arbitrary match relationships. Configure custom sharing reasons so ownership transfers/recalculation can be reconciled; verify support in the exact licence and org. Do not grant external users sharing administration. [Salesforce sharing architecture](https://architect.salesforce.com/docs/architect/fundamentals/guide/platform-sharing-architecture) and [SharingReason metadata](https://developer.salesforce.com/docs/platform/api-metadata/references/meta-types/metadata-sharingreason.html) describe the mechanisms; they do not prove every external SKU supports them.

**High-volume licence alternative is not approved for this full schema.** Sharing sets use account/contact relationship mappings; see [SharingSet](https://developer.salesforce.com/docs/platform/api-metadata/references/meta-types/metadata-sharingset.html). A direct Contact lookup can support self-access if the exact mapping/object is supported. Participant-to-Contact chained paths, two-party assignments, read/write distinctions and account sharing must be proven, not presumed. Do not promise that two lookups automatically grant both people access, or that arbitrary Apex share rows work for high-volume users. If a supported sharing-set variant cannot meet the matrix, choose a valid licence or stop for redesign; do not broaden Account access or replace record-level security with a system-mode portal facade.

Lifecycle: create grants before exposing a proposal; revoke promptly on role/membership/relationship loss, subject to approved post-closure access policy. Recompute custom-reason grants idempotently from current authority. Actor-level command checks deny immediately even if cleanup is delayed. **Direct record reads must also be closed**: critical suspension/revocation removes affected shares in the same transaction or disables the affected external identity/site access until a bounded cleanup completes. A nightly cleanup alone is not sufficient. Test membership revocation, account-owner change, share recalculation, duplicate reasons and ownership transfers. Monitor stale shares. Avoid Account owner/role hierarchy placement that implicitly reveals unrelated participants.

Public guest access: keep the guest profile minimal; only necessary page/controller access and read fields for Public_Mentor and programme summaries. Guest sharing rules, not ownership assumptions, grant records. [Guest security guidance](https://help.salesforce.com/s/articleView?id=platform.networks_guest_profile_best_practices.htm&language=en_US&type=5) restricts record access. No guest access to source records or generic lifecycle services. Self-registration is a separately constrained entry point. Public projection withdrawal must be atomic with authoritative approval/consent changes; time expiry must be checked server-side for directory results and tested against direct access/caches. Published fields are deliberately public and not recoverable from copies already made by visitors.

## Apex/Flow trust boundary

Use `with sharing` for LWC-facing controllers, explicit user-mode queries and DML for permitted ordinary operations, and LDS/UI APIs where suitable. [Secure Apex guidance](https://developer.salesforce.com/docs/platform/lwc/guide/apex-security) distinguishes record sharing from CRUD/FLS and describes explicit access modes and `stripInaccessible`. Do not depend on release-specific implicit defaults. Fail closed for required fields; stripping an inaccessible field must not accidentally disable a security decision. Validate class access, parameters and output fields; allowlist dynamic query/filter fields and bind values.

Some domain writes (protected approval/state, audit, counters, sharing and outbox) require a **small privileged service**. It verifies the initiating actor from the session, current Custom Permission + business scope + target record, and validates command-specific allowed fields before any explicit system-mode operation. It never accepts arbitrary sObject payloads, actor User IDs, owner IDs or sharing principals from the client. Maintain this exception list per method, test it, and do not use it to bypass licence entitlements. An external user can lack direct Create on audit/delivery objects while the restricted service writes them for integrity. Underlying entitlement still requires vendor confirmation.

Record-triggered Flow/system-context Apex may bypass ordinary sharing; document execution context per automation. Screen Flow is not a grant of authority. Critical invocable commands call the same policy/service used by LWC/internal triggers. Triggers also guard generic imports/direct DML and undelete; a service context marker must be private and command-scoped, not a public Boolean bypass. Async work carries an immutable actor/correlation reference and rechecks current eligibility/access where action is still user-authorised. Provider principals have their own minimal permissions.

## Identity, files and integration security

Use Salesforce session protections, email verification and approved Google/SSO configuration. Require internal/admin MFA; determine external MFA/step-up and recovery policy against the purchased identity features. Secure identity linking and email change; rate-limit/abuse-protect registration with supported Salesforce capabilities. No credentials in source/custom objects/LWC. Configure Named/External Credentials later for approved provider endpoints; [credential schema](https://help.salesforce.com/s/articleView?id=xcloud.nc_parts_of_nc.htm&language=en_US&type=5) separates endpoint, authentication and principal authorisation. No API integration is pre-authorised by this blueprint.

Files: no guest upload of verification documents in baseline. Authenticated evidence gets explicit parent/link access and restricted visibility; test preview, download, version history and public distribution URLs. Do not attach private evidence to Public_Mentor or published CMS content. Treat private file links and meeting URLs as confidential. No native recordings/transcripts initially; minimise safeguarding data and restrict attachments if later authorised.

## Privacy, consent, POPIA and reporting

The [South African POPIA text](https://www.justice.gov.za/legislation/acts/2013-004.pdf) addresses retention (s14), security safeguards (s19), operator arrangements (s21), compromise notification (s22), data-subject rights (ss23–24), unsolicited electronic communications (s69) and cross-border transfers (s72). These are design inputs; the Information Officer/legal owner must determine applicability, lawful bases, notices, contracts, transfer safeguards and incident procedures. Salesforce hosting is not itself proof of compliance, and consent is not the only possible lawful basis.

Proposed controls: purpose-specific versioned agreements; separate directory/photo publication choice and marketing choice from necessary service terms; accessible withdrawal; collect adult attestation minimally; approved retention schedule by record family with explicit legal holds, deletion/anonymisation jobs and independent review. Keep acceptance evidence proportionate and distinguish deletion of account login from retention of lawful records. Record data location/subprocessors, providers receiving participant details and cross-border assessment. Define access/correction/export requests without exposing counterpart notes or reporter identity. No fixed statutory retention duration is invented.

Internal custom report types cover programme/cohort → enrolment → assignment → sessions/goals/outcomes with documented joins and denominators. Separate raw Feedback, Private_Note, Safeguarding_Case, audit and consent evidence from routine report folders. Coordinator dashboards show assigned-programme data; leadership dashboards use approved aggregates with minimum-group suppression (threshold pending), no contact detail drill-through. A running-user dashboard can reveal its owner's broader data: choose running-user/folder settings deliberately and test with each persona. External reports/dashboards are not baseline; entitlement and row safety must be proven before use. Participants get scoped LWC summaries instead.

Audit_Event records business actor/action/time/reason, state change and policy version within the transaction. Standard field history/setup audit capabilities supplement it; retention/field coverage and licensed Shield/Event Monitoring/Field Audit Trail features are not assumed. No secrets or private note bodies in logs. Permission checks and restricted mutation make logs operationally append-only, not tamper-proof from full admins. Define independent backup/export, RPO/RTO and restore drills including relationships/shares/consent; recycle bin and field history are not complete backups. Real production feasibility requires owner-approved monitoring, incident handling and restore evidence.

## Required negative tests

Guest direct query/record-ID probing; private fields in DTOs; wrong participant/other programme; mentor role pending/revoked; dual-role isolation; malformed actor/Contact/owner IDs; inactive agreement; read-only share with forged edit; unassigned coordinator; revoked programme membership; expired publication; private goal versus shared plan; feedback counterpart; file download; join URL/report export; async after revocation; API/import bypass; sysadmin trust boundary documented. `System.runAs` exercises sharing but is not by itself proof of CRUD/FLS—assert explicit user-mode failures and test real licensed users later. No such runtime tests have run in 00B.
