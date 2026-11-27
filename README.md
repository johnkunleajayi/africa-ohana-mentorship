# Africa Ohana Mentorship Hub

<!-- POC_STRATEGY_START -->
## Project Purpose & Proof-of-Concept Strategy

**Project:** Africa Ohana Mentorship Hub  
**Project type:** Salesforce-native Proof of Concept (PoC)  
**Development environment:** Trailhead Playground  
**Authorised org alias:** `AfricaOhanaDev`  
**Current objective:** Build, test, simulate, and demonstrate a complete mentorship platform.

### Vision

Demonstrate that Salesforce can support a complete, modern,
secure, branded mentorship management platform for the
Africa Ohana community.

The project is an independently developed proof of concept
intended to showcase what is possible with Salesforce.

It is not currently an implementation within Africa Ohana's
production Salesforce organization.

### Proof-of-Concept Objectives

1. Build a functional Salesforce-native mentorship platform.
2. Use Experience Cloud for public and participant-facing experiences.
3. Build branded Lightning Web Component (LWC) interfaces.
4. Implement mentor and mentee registration and onboarding.
5. Support independent mentor verification and approval.
6. Support programme discovery, enrollment, and eligibility.
7. Implement mentorship requests, matching, and mutual acceptance.
8. Support coordinator oversight and programme-specific approvals.
9. Manage mentorship assignments, goals, and progress.
10. Demonstrate consent, access controls, audit, and reporting.
11. Test realistic end-to-end journeys using synthetic data.
12. Present the working solution to Africa Ohana leadership.

### Technology Strategy

The platform will be built entirely within Salesforce.

- Salesforce Experience Cloud for public and participant portals.
- Salesforce-managed identity and authentication.
- Lightning Web Components for branded user experiences.
- Salesforce Flow for appropriate process orchestration.
- Apex for secure business logic and transactional operations.
- Salesforce standard and custom objects for data.
- Salesforce-native reporting, security, and governance.
- External meeting links initially.

No separate frontend framework, application backend,
external relational database, or worker infrastructure
is planned.

### Development and Simulation Strategy

The authorised Trailhead Playground is the development,
testing, and demonstration environment.

Development should continue incrementally through the
approved implementation milestones.

Use synthetic demonstration data when the relevant
functional journeys are ready for testing.

Do not create operational or sample records prematurely.

Production licensing, infrastructure, and organizational
procurement decisions are not prerequisites for developing
the proof of concept.

Actual Playground limitations must still be verified and
documented. Security, privacy, and access-control safeguards
remain part of the prototype.

### Demonstration and Potential Adoption

The initial deliverable is a working demonstration showing
the mentorship lifecycle from registration through completion.

Africa Ohana leadership may review the solution and decide
whether to adopt, sponsor, or deploy it in their Salesforce org.

Any future deployment or transfer to Africa Ohana's org
requires separate authorization, environment assessment,
security review, and deployment planning.

No production adoption, transfer, or deployment is assumed.

### Current Development Position

- Milestone 01: Completed.
- Milestone 02: Completed and verified.
- Post-Milestone 02 internal Lightning configuration: Deployed.
- Milestone 03: Next planned development milestone.
- Experience Cloud participant experience: Not yet implemented.
- End-to-end mentorship simulation: Not yet completed.

The implementation roadmap remains the authority for
milestone scope, dependencies, and acceptance evidence.

<!-- POC_STRATEGY_END -->


<!-- CURRENT_PROJECT_STATUS_START -->
## Current Project Status — 27 November 2026

**Project:** Africa Ohana Mentorship Hub  
**Official root:** `C:\africa-ohana-mentorship`  
**Authorised Salesforce org:** `AfricaOhanaDev`  
**Architecture:** Entirely Salesforce-native  
**Stage:** Post-Milestone 02 internal application configuration  
**Participant-ready:** No  
**Milestone 03:** Pending explicit approval

### Product vision

Africa Ohana Mentorship Hub is a Salesforce-native mentorship
management platform for the Africa Ohana community.

The product supports structured mentorship programmes connecting
approved mentors and eligible mentees, with programme discovery,
registration, mentor verification, enrollment, matching, mutual
acceptance, assignments, goals, progress tracking, and completion.

The intended architecture includes:

- Experience Cloud for public discovery, registration, authentication,
  and participant portals.
- Branded Lightning Web Components for mentor and mentee experiences.
- Internal Salesforce Lightning for administrators and coordinators.
- Salesforce Flow for appropriate business process orchestration.
- Apex for secure business services, matching, capacity enforcement,
  transactions, and asynchronous processing.
- Salesforce standard and custom objects for application data.
- Salesforce-native reporting, consent, audit, and privacy governance.
- External meeting providers through secure meeting links initially.

No separate React/Next.js frontend, Django backend, Neon/PostgreSQL
database, or Celery/Redis infrastructure is planned.

### Verified Milestone 02 baseline

Codex completed and verified Milestone 02.

Deployment: `0Afg800000NlVeECAV`

The milestone delivered:

- 12 custom objects.
- 123 custom fields, including 13 Contact fields.
- 22 relationships.
- 64 validation rules.
- Four restricted internal permission sets.
- Agreement-evidence integrity trigger and schema test class.
- Nine passing deployment tests.
- Independent verification of deployed metadata.

The original evidence and verification report remain preserved under
`docs/validation/milestone-02/`.

### Post-Milestone 02 development additions

The following work was completed after the Codex Milestone 02
deployment and is not part of its original 205-component baseline.

**Internal Lightning Application**

- Created and deployed `Africa Ohana Mentorship Hub`.
- Application API name: `Africa_Ohana_Mentorship_Hub`.
- Includes relevant standard navigation, mentorship custom-object
  tabs, Reports, and Dashboards.

**Custom Object Tabs**

Created and deployed tabs for all 12 mentorship custom objects:

1. Acceptance
2. Agreement Version
3. Assignment
4. Audit Event
5. Delivery Intent
6. Enrollment
7. Goal Update
8. Goal
9. Match Request
10. Mentor Application
11. Programme
12. Public Mentor

**Page Layouts**

- Retrieved the 12 existing custom-object Page Layouts.
- Added available custom fields while preserving existing sections.
- Validated and deployed all 12 layouts successfully.
- Verified the Programme New-record form displays its custom fields,
  including mentorship information, dates, capacity, and status.
- The other 11 layouts have not yet been individually verified in
  the Salesforce user interface.

**Development Permission Set**

- Created `Africa_Ohana_Mentorship_Full_Access`.
- Assigned it to the authorised development administrator.
- Configured custom-object permissions, app/tab visibility, and
  applicable field-level access.
- This is a development convenience, not the approved final
  role-based security model.
- The four restricted Milestone 02 permission sets remain part
  of the original architecture and must not be silently replaced.

### Current implementation boundaries

The internal Lightning application is available, but the complete
mentorship platform is not yet implemented.

Outstanding capabilities include:

- Experience Cloud activation and licensing verification.
- Public programme discovery and registration.
- Salesforce-managed participant authentication and provisioning.
- Branded mentor and mentee LWC portals.
- Mentor application and verification workflows.
- Mentee enrollment and programme eligibility workflows.
- Matching and mutual acceptance processes.
- Programme-configurable coordinator approvals.
- Transaction-safe mentor capacity and assignment controls.
- Goal management, updates, and mentorship completion workflows.
- Notifications and reliable asynchronous processing.
- Relationship-aware record access and persona-specific security.
- Consent, safeguarding, audit, retention, and privacy governance.
- Reporting, accessibility, integration, and end-to-end testing.

### Development rules and next checkpoint

- Do not create sample or operational mentorship records yet.
- Do not activate Experience Cloud or provision external users
  without completing the relevant readiness gates.
- Do not assume the development full-access permission set is
  suitable for production.
- Do not replace the approved Salesforce-native architecture.
- Do not start Milestone 03 without explicit approval.
- Review `docs/architecture/IMPLEMENTATION_ROADMAP.md` and
  the relevant architecture specifications before approving
  further milestone implementation.
- Keep this status section updated as implementation progresses.

<!-- CURRENT_PROJECT_STATUS_END -->


Official root: `C:\africa-ohana-mentorship`. **Current direction: entirely Salesforce-native. Milestone 02 is deployed and verified** in the authorised AfricaOhanaDev Playground (27 November 2026, Africa/Lagos). Brand research, blueprint and readiness evidence are preserved. **Stop before Milestone 03 and await approval.**

## Milestone 02 deployed data model

[Deployment and verification report](docs/validation/milestone-02/README.md): Salesforce deployment `0Afg800000NlVeECAV` succeeded with **205 components**, comprising 12 custom objects, 123 custom fields (13 on Contact), 64 validation rules, four internal permission sets, one agreement-evidence integrity trigger and its schema test class. Read-only live verification confirmed all 123 fields, 22 relationships, 64 rules and permission grants. Nine deployment tests passed; independent post-deployment method results all passed, with 100% reported trigger coverage.

Source: `force-app/main/default`; scoped package: `manifest/milestone-02.xml`; modular source/verification tooling: `scripts/metadata/`. The approved [MVP model](docs/architecture/MVP_DATA_MODEL_AND_PORTABILITY.md) field inventory matches source exactly. Four internal sets remain **unassigned and read-only**, with no Contact CRUD or broad record/system permissions. 488 applicable FLS entries are explicit; the required Goal master-detail field inherits access because independent FLS is unsupported.

Digital Experiences remains disabled; no site, external-user permissions/users, application screens or onboarding/business workflows were created. Private custom-object OWD is deployed, but hierarchy access was not disabled through the unsupported metadata property. Capacity concurrency, privileged state-transition/key-generation services, complete user/relationship security and portal activation remain future gates. This milestone deployed the schema, not a participant-ready application. No dependencies installed, Git commit or push.

## Milestone 01 readiness

- [Org readiness report](docs/architecture/ORG_READINESS_REPORT.md): verified development capabilities, limitations, final structure and activation/licensing gates.
- [Saved org evidence](docs/architecture/ORG_READINESS_EVIDENCE.json): targeted read-only snapshot, without credentials.
- [MVP data model and portability](docs/architecture/MVP_DATA_MODEL_AND_PORTABILITY.md): proposed 10 external-facing objects plus two internal objects, private profiles on Contact, relationships and explicit custom-field FLS requirements.
- [Consolidation manifest](docs/setup/DX_CONSOLIDATION_MANIFEST.json): all 12 generated files preserved/hash-verified; temporary `africa-ohana-sfdx` directory removed only after verification. Generic vendor README retained under `docs/setup/`.

Historical Milestone 01 baseline: root API 68.0/`force-app` and target AfricaOhanaDev verified; Digital Experiences disabled, eight templates and no visible sites returned. External sharing and production rights remained unverified. Source directories were empty at that point. Milestone 02 subsequently created/deployed the schema described above; activation/external-user gates remain open.

## Architecture

Experience Cloud hosts public discovery, registration, Salesforce-managed login and branded LWC participant portals. Standard Account/Contact/User provide identity foundations; custom objects store mentorship business records. Flow orchestrates simple journeys; Apex services enforce scoped access, matching, capacity/scheduling transactions and durable asynchronous work. Coordinators/admins primarily use internal Lightning. Reporting, consent, audit and privacy governance stay on Salesforce. Meet/Teams/Zoom remain external meeting providers, with secure manual links initially and API adapters later if approved.

The former Next.js/React/TypeScript/Tailwind application stack, Django/DRF, PostgreSQL/Neon and Celery/Redis are **superseded, not to be implemented**. `frontend/public/brand/` remains an asset location, not a frontend scaffold. `backend/` remains empty. No separate application server/database/worker infrastructure is planned.

## Milestone 00B documents

All paths below are relative to the official root.

| File | Purpose |
|---|---|
| [docs/architecture/SALESFORCE_SOLUTION_BLUEPRINT.md](docs/architecture/SALESFORCE_SOLUTION_BLUEPRINT.md) | Architecture decision, persona boundaries, evidence and feasibility gates |
| [docs/architecture/SALESFORCE_DATA_MODEL.md](docs/architecture/SALESFORCE_DATA_MODEL.md) | 34 proposed custom objects, standard objects, relationships, ownership, statuses and invariants |
| [docs/architecture/EXPERIENCE_CLOUD_ARCHITECTURE.md](docs/architecture/EXPERIENCE_CLOUD_ARCHITECTURE.md) | LWR proposal, provisioning, external licence inventory and branded LWC contract |
| [docs/architecture/SECURITY_AND_ACCESS_MODEL.md](docs/architecture/SECURITY_AND_ACCESS_MODEL.md) | CRUD/FLS/sharing/relationship enforcement, governance, reporting and POPIA |
| [docs/architecture/MATCHING_AND_AUTOMATION.md](docs/architecture/MATCHING_AND_AUTOMATION.md) | Explainable matching, Flow/Apex split, locking, reliable jobs and tests |
| [docs/architecture/IMPLEMENTATION_ROADMAP.md](docs/architecture/IMPLEMENTATION_ROADMAP.md) | Dependent milestones, acceptance evidence, owners and pending decisions |
| [docs/architecture/ARCHITECTURE_REVIEW.md](docs/architecture/ARCHITECTURE_REVIEW.md) | Current Salesforce suitability/risk review |
| [docs/architecture/ARCHITECTURE_REVIEW_M00_SUPERSEDED.md](docs/architecture/ARCHITECTURE_REVIEW_M00_SUPERSEDED.md) | Byte-preserved prior review, historical only; its stack approvals no longer apply |

The full 34-object schema remains the logical expansion blueprint, not metadata: 27 objects have some external use, with proposed direct-use unions of 25 mentor / 23 mentee / 26 combined. The narrower Milestone 01 MVP proposal is the recommended first scope, subject to approval; it does not silently replace the long-term model. Written contractual accounting of direct and service-mediated use remains required. No production licence selected/purchased.

## Preserved Milestone 00 brand deliverables

Unchanged from 12 November 2026; no repeat website research. Observed values, application proposals and pending decisions remain separated in tokens. Existing accessible variants, proposed light/dark themes and WCAG 2.2 AA requirements carry into LWC.

- `docs/brand/BRAND_AUDIT.md`
- `docs/brand/DESIGN_SYSTEM.md`
- `docs/brand/DESIGN_TOKENS.json`
- `docs/brand/SOURCE_EVIDENCE.json`
- `docs/brand/ASSET_MANIFEST.json`
- `docs/brand/VALIDATION.json`
- `docs/brand/screenshots/desktop-1440-header.jpg`
- `docs/brand/screenshots/desktop-1440-footer.jpg`
- `docs/brand/screenshots/tablet-768-header.jpg`
- `docs/brand/screenshots/mobile-390-header.jpg`
- `docs/brand/screenshots/mobile-390-navigation.jpg`
- `frontend/public/brand/africa-ohana-official-header.webp`

Original audit logo-rights/master/variation and screenshot coverage/softness limitations remain recorded; 00B does not reclassify unverified properties. Original validation JSON retains logo/image checksums and 20 passing proposed text-colour pairs. No font binaries added.

## Policies retained

Hybrid cohort/continuous mentorship; separate verified mentor approval; open adult (18+) mentee registration with programme eligibility; approved public professional profiles and protected private contacts; mentee requests/coordinator proposals with both participants accepting; programme-configurable coordinator approval; transaction-safe global/optional programme capacity; configurable duration/windows; external meetings; multiple scoped roles and relationship permissions; consent/audit/safeguarding and privacy-aware reporting.

## Feasibility and outstanding decisions

Salesforce-native architecture is suitable **conditionally**. Milestone 01 verified the authorised Developer Edition org and API compatibility by read-only inspection. Actual external-user use rights/sharing, provisioning and LWR/Flow runtime compatibility remain untested; future production edition/entitlements require separate confirmation. Ordinary Customer Community/Plus allowances cannot be assumed to cover either scope without review, including internal service-mediated objects. No free/nonprofit entitlement, price or production certification is claimed.

Business/privacy gates: reservation TTL/cap semantics, paused/closed access, eligibility evidence, identity recovery/MFA, publication/file consent, private note/feedback/safeguarding scope, retention/holds, POPIA/transfers, reporting thresholds, quotas/budget and backup RPO/RTO. Roadmap names owners and blocking milestones. These block relevant future implementation, not delivery of 00B.

## Historical Milestone 00B validation

00B checks: six required new documents; updated README/current review; prior review preserved separately; local Markdown references valid; object/entitlement counts consistent; all 12 brand files unchanged by SHA-256; no application/metadata additions. Claims were researched using official Salesforce documentation and POPIA primary text. No Salesforce runtime, concurrency, licensed-user, accessibility, provider or deployment tests were run or claimed.

Tools: existing PowerShell for inspection/hash checks, patch tooling for Markdown and official technical/legal web reading. No dependencies installed, D: drive used, unrelated projects changed, org connected/modified, screens/metadata/database created, paid service activated, deployment, commit or push. All 00B project writes are inside this root.

## Milestone 01 validation and stopping point

Consolidated configs and manifest hashes verified; root DX/package configuration and local documentation references checked; metadata directories remain empty; all 12 brand files unchanged. Generated JS tooling is preserved but dependencies were not installed, so lint/Jest runtime is not certified. Existing example scripts/scratch definition were not executed. The resumed finalization reused saved evidence and made no further org calls. See the readiness report for the exact findings and remaining gates.

Milestone 01 evidence remains historical. **Milestone 02 delivered and verified; do not begin Milestone 03 without explicit approval.**
