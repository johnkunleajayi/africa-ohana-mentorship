# Salesforce solution blueprint — Milestone 00B

Decision date: 27 November 2026, Africa/Lagos. Status: implementation blueprint, conditional on org/licensing validation; no org inspected, connected or changed. All object/API names are proposals, not metadata. User-approved direction: entirely Salesforce-native. Milestone 01 has not begun.

## Architecture decision

Experience Cloud hosts public pages, registration, Salesforce-managed authentication and authenticated mentor/mentee portals. Experience Builder plus branded Lightning Web Components (LWC) deliver the experience. Account/Contact/User provide identity foundations; custom objects hold mentorship business records. Flow orchestrates simple user journeys and noncritical automation; Apex domain services enforce permissions, transactional invariants, matching and asynchronous integration. Salesforce reports/dashboards serve internal programme teams. There is no separate web server, database or worker fleet.

Next.js, React, TypeScript/Tailwind as an application stack, Django/DRF, PostgreSQL/Neon and Celery/Redis are superseded and must not be implemented. Existing `frontend/public/brand/` is a preserved asset location, not permission to scaffold a frontend. Empty `backend/` is historical. The unchanged prior review is [ARCHITECTURE_REVIEW_M00_SUPERSEDED.md](ARCHITECTURE_REVIEW_M00_SUPERSEDED.md).

```mermaid
flowchart LR
  Visitor[Public visitor] --> Site[Experience Cloud / LWC]
  Member[Mentor or mentee] --> Identity[Salesforce identity]
  Identity --> Site
  Staff[Coordinator / administrator] --> Internal[Internal Lightning app]
  Site --> Gate[User-mode controllers and policy checks]
  Internal --> Gate
  Gate --> Domain[Apex domain services]
  Flow[Flow orchestration] --> Domain
  Domain --> Data[Salesforce standard and custom objects]
  Domain --> Intent[Durable delivery intents]
  Intent --> Jobs[Queueable / scheduled Apex]
  Jobs --> Credentials[Named / External Credentials]
  Credentials --> Providers[Meeting / email providers]
  Data --> Reports[Scoped internal reports and dashboards]
```

External meeting providers remain allowed integrations; all mentorship state, orchestration and UX stay in Salesforce. Initial sessions can use validated coordinator-provided Meet/Teams/Zoom links. Native conferencing, AI matching and external application middleware are out of scope.

## Personas and scope

Visitors browse only consented public mentor projections and published programme summaries. Registered adults can onboard as mentees subject to eligibility or submit a mentor application. Mentor approval is distinct from account activation. One Contact/participant can hold both roles. Coordinators are normally internally licensed users, scoped to assigned programmes; administrators manage configuration/security, with separately audited access to sensitive records. If external volunteers need coordinator functions, their licences and access are a separate gate, not assumed equivalent to internal staff.

Cohort and continuous programmes share enrolment/matching services. Both participants must accept, consent must be current, and coordinator approval is required where programme policy says so. Global mentor limits and optional programme caps apply together as the proposed interpretation pending product sign-off. Public directory eligibility is approval + current programme eligibility + publication consent; no private contact information is published.

## Document map and authoritative boundaries

| Document | Owns |
|---|---|
| [SALESFORCE_DATA_MODEL.md](SALESFORCE_DATA_MODEL.md) | Entities, relationships, ownership, fields, integrity and lifecycles |
| [EXPERIENCE_CLOUD_ARCHITECTURE.md](EXPERIENCE_CLOUD_ARCHITECTURE.md) | Site/runtime, provisioning, licence matrix and UX |
| [SECURITY_AND_ACCESS_MODEL.md](SECURITY_AND_ACCESS_MODEL.md) | CRUD/FLS, record grants, privileged services and governance |
| [MATCHING_AND_AUTOMATION.md](MATCHING_AND_AUTOMATION.md) | Scoring, transactions, Flow/Apex split and tests |
| [IMPLEMENTATION_ROADMAP.md](IMPLEMENTATION_ROADMAP.md) | Ordered milestones, dependencies, acceptance and release gates |

Existing brand audit, screenshots, source evidence, tokens and official logo are retained byte-for-byte. Do not repeat brand extraction. The original report's screenshot/rights limitations remain historical evidence; the user's completion declaration for Milestone 00 does not convert unverified brand properties into facts.

## Platform evidence versus org assumptions

Sources checked 27 November 2026. These document platform capabilities, not the organisation's purchased entitlements. Some developer pages expose their substantive content through search indexing; the Salesforce Help licence table was available directly. No sales quote, contract, org edition or feature inventory was supplied.

| ID | Verified capability / constraint | Required org-specific evidence |
|---|---|---|
| SF1 | [Experience licence table](https://help.salesforce.com/s/articleView?id=users_license_types_communities.htm&language=en_US&type=5) distinguishes SKUs, object allowances and sharing/report features. It lists 10 custom objects for Customer Community/Plus and 100 for specified External Apps offerings. | Written SKU/use-right confirmation for this persona/object matrix, including service-mediated access; internal staff licences, login/member economics and sharing compatibility. Do not buy on a product name alone. |
| SF2 | [External-user creation](https://help.salesforce.com/s/articleView?id=platform.networks_create_external_users.htm&language=en_US&type=5) documents site-user provisioning in Enterprise, Performance, Unlimited and Developer editions, with a Contact/account association and account-owner role requirements. | Actual edition, Experience entitlement, licences, account model, provisioning privileges and external roles. Developer Edition is a test environment, not production capacity evidence. |
| SF3 | [SharingSet metadata](https://developer.salesforce.com/docs/platform/api-metadata/references/meta-types/metadata-sharingset.html) maps account/contact relationships; [sharing architecture](https://architect.salesforce.com/docs/architect/fundamentals/guide/platform-sharing-architecture) distinguishes available mechanisms. | Prove direct-contact self-access and two-person relationship sharing under the exact licence; never use a broad shared Account grant for unrelated participants. |
| SF4 | [Secure Apex](https://developer.salesforce.com/docs/platform/lwc/guide/apex-security) describes LDS, sharing and explicit database access modes. | Validate supported API version and negative CRUD/FLS/record tests. `with sharing` alone is not CRUD/FLS enforcement. |
| SF5 | [Enhanced LWR metadata](https://developer.salesforce.com/docs/platform/api-metadata/references/meta-types/metadata-digitalexperiencebundle.html) and [migration constraints](https://help.salesforce.com/s/articleView?id=sf.networks_migrate_troubleshoot.htm&language=en_US&type=5) distinguish site bundle types. | Runtime/template/component support, domains, deployment target compatibility and manual activation runbook. |

References for other controls are linked in their owning documents. No price, free tier, nonprofit grant or unlimited usage is promised. Count every object each external persona can access, even indirectly; no Apex/system-mode workaround to evade entitlement limits.

## Operational design and feasibility gates

Use small Apex services/selectors/policy classes and focused LWC feature bundles. Configuration: restricted custom metadata for versioned matching weights and feature flags; Programme records for business settings; Custom Labels for text. No hardcoded record IDs or secrets. Durable business/audit/delivery records stay in custom objects. Standard session identity remains Salesforce-managed.

Production prerequisites: owner-authorised sandbox and production environments; sufficient custom-object and storage allocation; supported sharing licence; domain and identity configuration; email verification/deliverability; async/Apex/report limits; monitoring and backup/restore ownership. Existing Salesforce customizations, nonprofit packages and Contact automation could conflict; inventory is deferred until authorised. Use production-like external licences for security validation, not only an administrator account or a Developer Edition prototype.

Reporting, privacy and consent owners must approve data visibility, retention, safeguarding procedures and cross-border processing before real participant data. Platform administrators with elevated permissions can bypass ordinary sharing; this is an organisational trust boundary, not a promise of absolute secrecy from Salesforce admins.

Implementation readiness means named interfaces/invariants, test cases and acceptance gates are specified. It does **not** mean production feasibility is certified. Current blockers are written licence confirmation, org inventory/runtime selection and unresolved business/privacy decisions. This milestone does not require org access to produce the blueprint and does not authorise future connections.
