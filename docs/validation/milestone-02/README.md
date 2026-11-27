# Milestone 02 — deployed MVP data model

27 November 2026, Africa/Lagos. **Salesforce confirmed deployment success to AfricaOhanaDev**, with org identity checked against the authorised target before deployment. No other org accessed. Milestone 03 has not begun.

## Deployment and verification

- Check-only deployment `0Afg800000NlEqICAV`: Succeeded; 205 components validated, zero component/test errors, nine tests passed.
- Actual deployment `0Afg800000NlVeECAV`: Succeeded, `checkOnly=false`; **205 components deployed**, zero component/test errors, nine tests passed.
- Independent post-deployment Apex run `707g800001061fN`: Passed; all nine returned test-method rows Pass, zero failures, 100% reported coverage. CLI summary reports ten passing/testsRan while its detailed method list contains nine; both counts are retained in raw evidence rather than equated.
- Agreement immutability trigger coverage: **24/24 executable locations**, no uncovered locations.
- Read-only Metadata API comparison: **12 custom objects, 123 custom fields, 22 relationships, 64 active validation rules and four permission sets** matched source. All 488 applicable read/edit FLS decisions matched expected grants/default-deny behavior.
- New permission-set assignments: **zero**. Digital Experiences remains **disabled**. No site, external permission sets, production users or app screens created. Schema tests use rollback-isolated synthetic data, not persisted seed records.

Deployment commands explicitly used `--target-org AfricaOhanaDev --api-version 68.0`, the scoped `manifest/milestone-02.xml`, and `--test-level RunSpecifiedTests --tests AO_MvpSchemaTest`. The installed CLI was not upgraded and no dependencies installed. Read-only verification used the existing CLI SDK with an explicit alias and supplied expected-org-ID guard. No access tokens or credentials are recorded; raw Salesforce evidence includes normal deployment/user attribution and must not be treated as portable application configuration.

## Implemented objects and fields

| Object | Custom fields | Relationships / security |
|---|---:|---|
| Contact (standard) | 13 | Private mentor/mentee profile attributes; existing standard-object OWD/profile settings unchanged |
| Programme__c | 11 | One cohort or continuous delivery; private internal/external defaults |
| Enrollment__c | 8 | Restricted Contact + Programme lookups; canonical unique scope key |
| Mentor_Application__c | 8 | Restricted applicant Contact; optional reviewer User lookup |
| Public_Mentor__c | 11 | Private source Contact lookup; unique slug/publication key; no public access granted |
| Match_Request__c | 8 | Restricted requester/preferred mentor Contact + Programme; unique open/command keys |
| Assignment__c | 14 | Restricted mentor/mentee Contact, Programme and optional Request; unique live pair/command keys |
| Agreement_Version__c | 6 | Versioned long-text terms and verified SHA-256; published content immutable |
| Acceptance__c | 9 | Restricted Person/Version lookups; exactly one Assignment/Enrollment/Subject scope; append-only events |
| Goal__c | 9 | Restricted Assignment/mentee lookups; private/self or shared intent |
| Goal_Update__c | 6 | **Master-detail to Goal**, no reparenting; inherited sharing; restricted author Contact |
| Audit_Event__c | 9 | Independent restricted audit evidence; append-only updates |
| Delivery_Intent__c | 11 | Restricted recipient Contact, unique dedupe key, lease/retry fields; no worker activated |

The 123-field inventory exactly matches every qualified custom field in the approved MVP FLS table; there are no additional custom objects or fields. Source is under `force-app/main/default/objects/`. Stable API names, restricted lifecycle picklists, integer capacity/progress/version fields, text/long-text evidence and dates are encoded in `scripts/metadata/model_fields.py`. Where specifications did not fix scalar lengths or demographic-neutral career-stage choices, conservative field types/lengths and restricted labels are recorded there; languages/timezones remain text for later service validation, not fabricated fixed global catalogues.

All 11 independently owned custom objects have Private internal/external OWD. Goal Update uses ControlledByParent. Auto-number Name fields avoid storing private names as identifiers. No public groups, role/participant shares, queues, record ownership assignments or guest grants are created.

## Permission sets and FLS

Four **unassigned internal read capabilities**: AO_Programme_Coordinator, AO_Programme_Leadership, AO_Governance_Reviewer and AO_Operations_Monitor. They separate operational data, leadership summaries, agreement/acceptance/audit review and delivery monitoring. No Create/Edit/Delete, View All/Modify All Records, broad system permission or Contact CRUD is granted. Contact custom fields and lookups into unavailable record families are denied. Existing administrator profiles/system rights are not reconfigured or claimed to be constrained by these additive permission sets.

Each set declares 122 custom-field read/edit decisions: **488 explicit entries**, with edit=false throughout. These sets intentionally do not provide the later privileged lifecycle commands or broad direct status editing. Salesforce permission sets are additive: false/omitted means no grant from this set, not a revocation of another profile/set. Live Metadata API may omit false rows; verification checks effective grants from each set against source and treats absence as no grant. It does not certify each existing user's complete permission union.

The single field-level exception is `Goal_Update__c.Goal__c`: a required master-detail relationship does not support independent FLS metadata. Its access is inherited through parent/detail object permissions; it is explicitly classified in source verification and omitted from unsupported fieldPermissions entries. Other requiredness uses active validation rules rather than universally required field flags, preserving explicit FLS and identical DML-requiredness.

These are foundations, not an active participant portal. Internal record/relationship scope still requires deliberately authorised ownership/shares and future service checks. No internal set was assigned to an external or internal user. Existing Contact/Account sharing remains a future privacy gate; ordinary coordinators get no Contact CRUD in this package.

## Integrity and automated tests

64 active validation rules cover required references/data, dates, nonnegative limits/counts, adult attestation consistency, application decision evidence, canonical unique scope/pair/request keys, immutable identity relationships, no self-match, reservation/activation/closure summaries, publication completeness/expiry/slug, consent scope/party/hash/effective version, goal subject/author/progress, append-only evidence and delivery lease/retry requirements. Unique text fields enforce scope/deduplication at the platform level. Rules can enforce same-row/parent facts, not cross-row transactional services.

One small production trigger, `AO_AgreementVersionGuard`, adds long-text/SHA-256 immutability and published/retired deletion protection that formula validation cannot fully express. It has no SOQL/DML/callouts and processes all incoming records. No application service, Flow, LWC or external integration was added. Its tests cover content/hash changes, invalid status reversions, retirement, missing text and deletion.

`AO_MvpSchemaTest` covers positive DML and negative requiredness/dates/capacity/eligibility, canonical/duplicate keys, publication, self-match, activation evidence, scoped/append-only consent, goal authorship/progress, **200-record bulk goal updates**, audit immutability, delivery lease, restricted picklists and reparenting. Test fixtures/queries explicitly use system mode to test schema constraints without expanding application FLS; they do not stand in for future user-mode/role/relationship security acceptance tests. No SeeAllData dependency or persistent test users.

## Platform adjustments and scope limits

1. `grantAccessUsingHierarchies` is not a supported CustomObject Metadata API property. Check-only validation caught it; it was removed. Private OWD is deployed, but **hierarchy access was not disabled**. Confirm and separately configure/review effective role hierarchy behavior before participant data or scoped staff access. Do not claim Private alone excludes superiors.
2. Salesforce rejects `Restrict` for a lookup to User. Only `Mentor_Application__c.Reviewer__c` uses supported SetNull behavior; business-record lookups remain Restrict. Reviewer evidence/date/reason validation remains; no existing User was changed/deleted.
3. Master-detail independent FLS is unsupported as explained above. No public/external grants substitute for it.
4. Cross-row capacity locking, automatic key generation, actor-authorised state transitions, acceptance-row reconciliation, automatic unpublishing/revocation, age/eligibility services and actual relationship sharing remain later milestones. This package has the fields/uniqueness/local guards needed for them; **do not activate participant workflows or claim concurrency/consent enforcement from summary fields alone**. Live initial records are not seeded and permission sets are read-only/unassigned.
5. Production licences, Experience activation/runtime, external-user provisioning/CRUD/FLS/sharing, manual accessibility/UAT, safe Contact access and genuine simultaneous capacity tests remain unverified. There is no native video, public directory, notification worker or identity flow in this milestone.

The first check-only attempts failed on an unsupported metadata property, the User lookup constraint, then inaccessible test-fixture fields. Their evidence is retained as `check-only-attempt-01/02/03.json`. These were check-only transactions, not partially successful real deployments. Source was corrected, all tests passed, and only then the actual deployment ran.

## Evidence and reproducibility

- `source-verification.json`: specification inventory, local XML/FLS/portability checks.
- `source-contract.json`: expected fields/types/picklists/relationships/rules and grants.
- `check-only-deployment.json`, `deployment.json`: complete successful Salesforce responses.
- `post-deployment-tests.json`: independent test response and coverage.
- `deployed-verification.json`: live field/relationship/rule/sharing/permission comparison.
- `scripts/metadata/`: small generator/model/verification modules; no installed dependencies. `render_metadata.py` emits source from the checked-in model; `verify_source.py` checks exact specification/FLS coverage. `verify_org.cjs` performs read-only verification with caller-supplied target alias, org-ID guard and existing CLI SDK location.

Metadata contains no org IDs, usernames, instance URLs, auth tokens or environment-specific references. It is retained locally in Salesforce DX source format for version control; **no Git commit or push was performed**. Brand assets/research were preserved. No Digital Experiences activation/site creation, other-org access or Milestone 03 work. Recommended next: Milestone 03 identity/onboarding and scoped command/access proof, after separate approval and resolution of the relevant activation/licensing/Contact-privacy gates.
