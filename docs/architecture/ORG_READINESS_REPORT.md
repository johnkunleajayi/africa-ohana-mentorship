# Milestone 01 — Salesforce org readiness and project finalization

Completed 27 November 2026 (Africa/Lagos). Evidence: [ORG_READINESS_EVIDENCE.json](ORG_READINESS_EVIDENCE.json), captured during this milestone's earlier read-only inspection. Resumed work used that saved evidence without repeating org queries. **Local DX readiness passes; Experience Cloud activation, external sharing and production readiness remain gated.** No Milestone 02 work performed.

## Verified development environment

| Check | Result / evidence boundary |
|---|---|
| Target identity | Explicit `AfricaOhanaDev` query returned `00Dg800000TzXnyEAF`, matching the authorised org. This identifier is evidence only, never application configuration. |
| Edition | OrganizationType = Developer Edition; IsSandbox = false. Consistent with the supplied Playground context; not proof of a production subscription or a separately provisioned sandbox. |
| CLI | Existing `C:\Users\JOHN-KUNLE\AppData\Roaming\npm\sf.cmd`; version 2.103.7, Node 24.18.0. Used full path when session PATH/permissions hid the shim. No reinstall/update. |
| API | Project `sourceApiVersion` = 68.0; successful targeted Organization query and REST/Metadata reads at 68.0. Future metadata/component compatibility still needs validation. |
| DX project | Root `sfdx-project.json`: default package `force-app`, empty namespace, standard Salesforce login service URL. Existing project name `africa-ohana-sfdx` is a logical name, not a remaining nested project. No need to rename it. |
| Local target | Project `.sf/config.json` contains target-org `AfricaOhanaDev`; preserved. Every applicable CLI org command used `--target-org AfricaOhanaDev`. No alias enumeration or other-org access. |
| Source layout | `force-app/main/default` exists with standard generated metadata directories; **zero source files**. No objects/fields/classes/Flows/LWCs created. |
| Deployment/testing commands | Installed help confirmed `project deploy start` (API/test-level/dry-run options) and `apex run test`. Only help was invoked: no deployment, check-only validation, Apex test or anonymous Apex execution. |
| Local JS tooling | Generated package, ESLint/Jest/Prettier configs retained; no node_modules installed and no lint/Jest/format/prepare/Husky command run. Config presence is not proof that dependencies or tests work. Future direct/transitive dependency compatibility needs review before any approved install. |

The CLI REST command in this installed version identifies itself as beta. It was used for bounded GET inspection only and was not introduced into reusable automation. Settings were also read through the CLI's already-installed Salesforce SDK, explicitly resolving AfricaOhanaDev and checking its org ID before API calls. No auth tokens, usernames, instance URLs or auth files were copied into the evidence/report. Normal authenticated API usage consumes read quotas and can refresh local auth state; it did not change Salesforce business records or settings.

## DX consolidation and preservation

All 12 files from `africa-ohana-sfdx` were inspected, copied without overwrite conflicts and hash-verified before removing that temporary directory. The generic generated README was preserved as `docs/setup/GENERATED_DX_README.md`; it did not replace the project README. [DX_CONSOLIDATION_MANIFEST.json](../setup/DX_CONSOLIDATION_MANIFEST.json) records each destination and SHA-256. Final verification confirms all destinations still match. Existing root DX config, scratch definition and example scripts were retained; example anonymous Apex was **not executed**. Scratch definition is not a record of this org's actual settings and was not used to create a resource.

```text
C:\africa-ohana-mentorship\
├── sfdx-project.json
├── package.json, eslint.config.js, jest.config.js
├── .forceignore, .gitignore, .prettierignore, .prettierrc
├── .vscode\                 # preserved editor configuration
├── .husky\                  # preserved generated hook; not installed/run
├── .sf\, .sfdx\             # local CLI state; ignored, not portable/auth exports
├── config\project-scratch-def.json
├── force-app\main\default\  # standard metadata directories; no files
├── scripts\apex\hello.apex, scripts\soql\account.soql
├── docs\architecture\       # 00B blueprint + 01 report/evidence/MVP/roadmap
├── docs\setup\              # preserved generated README + transfer manifest
├── docs\brand\              # unchanged verified brand research/screenshots/tokens
├── frontend\public\brand\   # unchanged official logo
├── backend\                 # historical empty directory; no backend stack
└── README.md
```

Generated tooling configs are preserved exactly rather than automatically modernised. `.gitignore` excludes `.sf/`, `.sfdx/`, dependencies and local environment files. No Git actions, commits or pushes occurred. The template README's generic instructions are historical vendor guidance, not permission to create/deploy resources.

## Verified Playground capabilities

| Capability | Snapshot finding | What remains unverified |
|---|---|---|
| Digital Experiences | `CommunitiesSettings.enableNetworksEnabled = false`; standard external profiles for self-registration flag also false. | Activation, domain selection, login/self-registration and external provisioning were not attempted. |
| Experience templates | Eight templates returned to context user: Build Your Own; Help Center; Lightning Out (LWR); Customer Account Portal; Customer Service; Aloha; Build Your Own (LWR); Salesforce Tabs + Visualforce. | Template listing does not prove creation, enhanced-LWR status, component compatibility or publish rights. |
| Sites | Connect API returned zero visible communities/sites. Network SOQL returned INVALID_TYPE. | Disabled feature/unsupported object is recorded, not “fixed”; no independent site creation/provisioning test. |
| Custom objects | Tooling query returned zero visible custom-object definitions. Developer Edition documentation lists nominal 400 custom objects. | Exact remaining allocation including deleted/package objects was not exposed by the inspected limits API. Do not report “400 free slots” as an org measurement. |
| Apex | ApexClass/ApexTrigger metadata types available; zero unmanaged Apex classes in inspected query; async/test quota entries present. | No Apex creation, compilation, test execution or runtime authorisation verified. |
| Flow | Flow/FlowDefinition metadata types available; one default report-export protection Flow definition, with no active version. | No business Flow or LWR Screen Flow runtime tested. |
| Permissions | PermissionSet/PermissionSetGroup metadata available; 63 non-profile permission sets and 18 user roles returned. | Presence does not establish rights of a future external licence/profile. No permissions assigned or changed. |
| Sharing | SharingRules/SharingSet metadata available; external sharing model enabled; Account internal = ReadWrite, external = Private. | Custom-object OWD, two-party shares, self-Contact access, FLS and revoke behaviour need real licensed-user tests. |
| Guest settings | Snapshot reports enableSecureGuestAccess=false and community/portal user visibility=false. | No published site exists. Do not infer effective guest exposure or security from a legacy setting alone; test mandatory platform restrictions and actual guest access before release. |

Supporting platform references already used in inspection: [Developer Edition allocations](https://help.salesforce.com/s/articleView?id=xcloud.overview_limits_developer.htm&language=en_US&type=5), [Experience template GET resource](https://developer.salesforce.com/docs/platform/connect-rest-api/references/connect-rest-api-experience-cloud), [licence matrix](https://help.salesforce.com/s/articleView?id=users_license_types_communities.htm&language=en_US&type=5). These describe capabilities, not production entitlement for Africa Ohana.

### Licence entries observed

| UserLicense name | Total reported | Used |
|---|---:|---:|
| Customer Community | 5 | 0 |
| Customer Community Login | 5 | 0 |
| Customer Community Plus | 5 | 0 |
| Customer Community Plus Login | 5 | 0 |
| Partner Community | 5 | 0 |
| Partner Community Login | 5 | 0 |
| External Apps Login | 20 | 0 |
| External Identity | 7 | 0 |
| Salesforce | 2 | 1 |
| Salesforce Platform | 3 | 0 |

These are reported UserLicense quantities, **not** a verified count of production seats, monthly logins, legally interchangeable pools or proof of permitted participant use. Do not add member/login rows together. Full inventory is in evidence. External Identity/Chatter External are not substitutes for mentorship custom-object rights. No external users were created; no commercial licence or sharing choice approved.

### Relevant org limits

Snapshot maximums: data storage 5 MB, file storage 20 MB; DailyApiRequests 15,000 (14,983 remaining at that instant); DailyAsyncApexExecutions 250,000; DailyAsyncApexTests 500; ScheduledFlowRunLimit 250,000; SingleEmail 15. These are named API counters, with their platform-defined accounting periods—not a promise of unlimited jobs/messages or a launch-scale environment. PermissionSets reports max/remaining 1,500 while a separate query returns 63 non-profile definitions; do not equate those different accounting surfaces or infer 1,500 blank slots. Remaining counters are historical and change with normal usage. All returned counters are retained in evidence.

Use synthetic, small-volume fixtures later. This Developer Edition/Playground is suitable for bounded development experiments, not certified production capacity, deliverability, backups or a real-participant pilot.

## MVP and field-security recommendation

[MVP_DATA_MODEL_AND_PORTABILITY.md](MVP_DATA_MODEL_AND_PORTABILITY.md) defines 12 proposed objects, relationships, statuses, capacity/consent invariants, explicit custom-field FLS groups and portable deployment controls. Contact holds private profiles and dual-role capability; public projection is separate.

External-facing: Programme, Enrollment, Mentor_Application, Public_Mentor, Match_Request, Assignment, Agreement_Version, Acceptance, Goal and Goal_Update. Internal: Audit_Event and Delivery_Intent. All names end in `__c` in the schema proposal. Only Goal_Update uses master-detail to Goal; other business relationships are restricted lookups with independently controlled ownership/sharing. No field/object has been created.

Initial matching is coordinator-reviewed/manual with recorded rationale and hard eligibility/capacity checks; the full weighted skills/availability engine is deferred. One Programme represents one cohort delivery or a continuous delivery; grouped multiple cohorts, separate profile objects, sessions/provider APIs, full career plans, feedback/outcomes and advanced governance UI are later slices. This reduced scope needs product approval; the full 34-object blueprint remains intact. Minimal safeguarding/privacy/consent processes are required before any real-person pilot even when their case UI is deferred.

Ten external-facing objects does not certify compatibility with a 10-object licence: confirm dual-role permission unions, parent/child treatment, standard Contact rights and service-mediated use of the two internal objects with Salesforce. No privileged facade is proposed to evade licence limits.

## Ready now versus dependent work

| Work | Status / prerequisite |
|---|---|
| Local project/source organisation, documentation, logical schema/security review | Ready and completed within 01; no org modification needed. |
| Local algorithm/policy specifications, test-case design and target-independent source preparation | Technically possible without Experience activation, **but future code/metadata requires Milestone 02 approval**. |
| Internal schema/service foundation and synthetic-data tests | Candidate for separately authorised 02 work. Does not inherently require a public site; must first approve MVP scope, Contact privacy/sharing, FLS and explicit target guard. No claim that these tests already pass. |
| External onboarding, registration, discovery portal and LWR runtime tests | Require explicit permission to activate Digital Experiences/select domain/create site later, identity setup and a selected external test licence. Currently blocked. |
| External two-party sharing/CRUD/FLS/revocation acceptance | Requires chosen licence, appropriate site/user provisioning and negative licensed-user tests. Metadata-type presence is insufficient. |
| Public launch/production deployment | Requires future target-org inventory, written production entitlements/budget, privacy/asset rights, security/UAT/accessibility, monitoring/backup/recovery and explicit deployment/publication approval. Blocked. |

## Portability and remaining decisions

Keep API names/metadata and least-privilege permission sets in `force-app`; never embed this Playground's org ID, usernames or instance URLs in deployable artifacts. Alias/org-ID values in evidence are audit facts only. Stable developer-name references and reviewed target bindings replace runtime record IDs. Custom metadata later holds nonsecret defaults; business-data seeding, secrets/Named Credentials, Google callbacks, domains, site membership/guest profile and email identity are per-target reviewed setup. No current broad Account/legacy guest settings are copied wholesale. Every future custom field requires an explicit FLS inventory entry and effective-access tests; formulas/lookups/required fields are included.

Remaining decisions: approve narrowed MVP and role/Contact privacy model; choose development test licence and prove shares; authorise any Experience activation/site work separately; confirm production SKU/use rights and limits; settle reservation TTL/caps/closure, consent/retention/safeguarding, identity recovery/MFA, brand publication rights and recovery/operational ownership. No additional installation is necessary to finish 01.

## Acceptance and stopping point

Milestone 01 documentary/local finalization is complete: saved targeted evidence, verified transfer manifest and removal, root config/source checks, preserved brand files, readiness report, proposed MVP/FLS/portability and updated roadmap. Feature feasibility tests and production approvals remain explicit future gates, not falsely reported passes. This resumed portion issued no Salesforce command/API request. Entire milestone performed no deployment, metadata/application creation, setting changes, site activation/creation, package installs, commit/push or other-org access. **Stop before Milestone 02 and await approval.**
