# Experience Cloud architecture

27 November 2026. Proposed site and identity design, not a configured org. [Blueprint](SALESFORCE_SOLUTION_BLUEPRINT.md) defines the Salesforce-native boundary. No application screens or metadata created.

## Runtime and journeys

Prefer an **enhanced LWR Experience Builder** site with focused LWC components, subject to proving required identity, Flow, upload, navigation and accessibility support in the target release. Do not assume Aura-only Flow components work in LWR. If a required component fails the compatibility gate, document a native Aura Experience Cloud template alternative and obtain the runtime decision before building. Salesforce-native architecture remains unchanged.

One site has public routes and authenticated participant routes with separate navigation/audience configuration. Audience targeting is presentation only; Salesforce permissions and server policy enforce access. Internal coordinators/admins primarily use a scoped Lightning app; no need to force internal operations through an external-user licence. External coordinators, if required, need a separately validated entitlement and security design.

| Persona | Journey / authority |
|---|---|
| Visitor | Published programme summary, approved public mentor biography, accessible sign-in/registration; cannot send mentorship requests or see private source profiles |
| New participant | Verified Salesforce identity, current terms, 18+ eligibility attestation, profile completion, role choice; pending mentor may still be an eligible mentee |
| Mentee | Own enrolments/eligibility, search and request, accept proposal/agreement, schedule, manage career plan/goals, feedback/outcomes and private notifications |
| Mentor | Apply and respond to information requests; publication consent; expertise/language/availability; approved programmes and capacity; accept mentorships, sessions and shared goals |
| Coordinator | Assigned-programme reviews, eligibility exceptions with reason, explainable candidate suggestions, manual proposals, approval and operational reporting; no automatic private feedback/note/case access |
| Admin / safeguarding | Separate permission capabilities for configuration, access operations and restricted case handling; MFA and audited elevated operations |

## Self-registration and provisioning

Use Salesforce-managed login/session/password recovery and configured email verification. Google sign-in is a proposed Auth Provider/SSO capability subject to org/provider approval; no new identity credentials or Google project created here. Do not implement passwords, OAuth token stores or a custom authentication backend in LWC/Apex.

Registration flow: present privacy notice/minimal fields → validate verified identity via supported Salesforce mechanism → safely deduplicate/link Contact → create Participant and provisioning intent → provision external User/profile/licence/site membership → grant baseline permissions → show pending or active onboarding. Use trusted server configuration for profile, licence, Account, role and site identifiers; never accept privilege IDs from form inputs. Keep mentor approval separate and never grant coordinator/admin access based on a registration parameter or email domain alone.

The [external-user creation documentation](https://help.salesforce.com/s/articleView?id=platform.networks_create_external_users.htm&language=en_US&type=5) describes Salesforce User records and Account/Contact prerequisites. The account owner needs an appropriate role in documented provisioning paths. Validate the chosen account model, role-bearing user behaviour, usernames, nicknames, site membership, welcome/reset email and email-change reverification using the actual licence. Do not mass-link existing Contacts by email; use verified identity, invitation proof or manual review to prevent account takeover. Same-email/different-person and multiple-provider scenarios require secure resolution. One participant is not recreated for each role.

Setup DML (User/PermissionSetAssignment) and non-setup Contact/business writes can trigger [Mixed DML restrictions](https://help.salesforce.com/s/articleView?id=000315345&language=en_US&mode=1&type=1). Choose a supported registration API/handler and explicitly separate provisioning transactions with an idempotent request/saga; define rollback/compensation and orphan cleanup. Do not assume a Screen Flow or Queueable wrapper automatically makes all mixed operations legal. Provisioning failures show a generic recovery reference without revealing existing identity records. Disable guest access to generic User/Contact/Participant creation APIs; expose only the constrained, reviewed Salesforce registration mechanism.

## Licensing decision — release blocker

The [current licence matrix](https://help.salesforce.com/s/articleView?id=users_license_types_communities.htm&language=en_US&type=5) lists 10 custom objects for Customer Community and Customer Community Plus; some External Apps offerings have 100, with different underlying licence/SKU features. These are documented table values, not this org's entitlement or a product recommendation. Plus does not resolve the 10-object problem by itself. External Identity alone is not assumed to provide custom business-object access. Partner licences must not be selected simply as a technical workaround without permitted participant use rights.

Baseline requires **a commercially permitted external SKU with sufficient custom-object access AND supported fine-grained cross-participant sharing**. Request a written Salesforce quote/entitlement mapping for the exact licence (member/login), object inventory, Apex/Flow usage, storage, reports, API rights and external roles. If these cannot coexist within budget, stop for a product/licensing decision; do not flatten the normalized model or expose system-mode proxies to evade limits.

| Candidate | Technical position | Decision |
|---|---|---|
| Customer Community/high-volume | Contact/account sharing sets can suit self-access; full role/share-table behaviour cannot be assumed | Not accepted for full blueprint; object count and two-party access require validation/redesign |
| Customer Community Plus | Role-based sharing candidate; object allowance remains material constraint | Not accepted without expanded valid entitlement or explicit reduced scope |
| External Apps / other eligible platform offering | Potential object headroom; runtime/sharing/report/contract rights vary | Preferred category to investigate, **no specific SKU approved** |
| Internal Salesforce/Platform | Coordinator/admin custom-object work candidate | Check object allowances, feature rights, employee/volunteer terms and Experience site membership separately |

The solution has 34 custom objects. Licence inventory flags 27 as having external use; maximum multi-role union is larger than either single role. Proposed direct-use register (always narrow CRUD/FLS):

- Shared participant core (17): Participant, Taxonomy_Term, Participant_Tag, Availability, Programme, Cohort, Enrollment, Public_Mentor, Match_Request, Assignment, Agreement_Version, Agreement, Acceptance, Session, Session_Attendee, Notification, Private_Note.
- Mentor additions (8): Mentor_Profile, Programme_Mentor, Mentor_Application, Career_Plan, Goal, Goal_Update, Feedback, Outcome → **25 direct-use objects**.
- Mentee additions (6): Mentee_Profile, Career_Plan, Goal, Goal_Update, Feedback, Outcome → **23 direct-use objects**.
- Combined mentor/mentee direct-use union: **26 objects**. Safeguarding_Case is the 27th external-use object, **submit-service only** for any participant. Identity setup records and internal candidate/eligibility/provisioning services add contractual review scope even where object CRUD is absent.

Suffix `__c` is omitted in this register only. These are planning counts, not purchased entitlements; remove only genuinely unused permissions after final story mapping. A parent's visibility does not grant a lookup child, and a master-detail child's licence treatment still needs validation. No claim that record sharing or Apex suppresses object-count accounting.

## Public discovery boundary

Only Public_Mentor allowlisted fields and published Programme summary fields are guest-readable. Never expose Contact, Participant, source Mentor_Profile, application evidence, capacity counters, relationship links or meeting URLs. A separate programme summary object is unnecessary if guest CRUD/FLS strictly excludes Programme configuration and guest sharing limits records to publication-safe programmes; verify this against every API surface.

Apex publication service updates/hides the projection synchronously when approval, consent, programme eligibility or suspension changes. Time-driven expiry additionally needs a tested unpublish job and an enforceable fail-closed expiry gate: do not rely on a nightly job or an LWC filter for confidential withdrawal. If guest sharing criteria cannot enforce the selected expiry semantics, use explicit hide-at-policy-boundary plus monitored deadline enforcement and approve the public-data residual exposure risk before release; do not claim automatic time expiry revokes cached copies. Public data can be scraped/cached; consent explains this and cache invalidation is part of withdrawal handling. Public photos use only consented, approved derivatives without private metadata.

## Branded LWC implementation contract (future)

Reference unchanged `docs/brand/DESIGN_SYSTEM.md` and `DESIGN_TOKENS.json`; official/proposed/pending distinctions remain. Future wrappers map semantic tokens to component CSS custom properties and supported SLDS styling hooks. Do not overwrite global SLDS or pierce base-component shadow DOM. Use standard accessible controls where suitable; confirm hook/theme support per runtime. Official logo bytes/proportions stay unchanged; preserve a neutral plate in proposed dark mode. Use licensed fonts as approved static resources later, with fallbacks and licences; no third-party tracking font requests by default.

Feature bundles: public discovery/profile, onboarding/application, enrolment, proposals/agreements, mentorship workspace, sessions, career plan/goals and notifications. One component per coherent responsibility with small Apex controllers and explicit DTOs. Use LDS/UI APIs for permission-aware ordinary record interactions only where invariants allow; lifecycle commands call Apex. No React/Next.js/Tailwind app. View specification only, no screens built.

Meet existing 44px preferred targets, contrast variants (white on base teal is insufficient for normal text), labelled controls, focus return/dialog semantics, keyboard operation, responsive reflow, reduced motion and screen-reader error/status announcements. Test 390/768/1440px plus 320px reflow, both themes and 200% text scaling. No CSS colour inversion as a dark theme. LWC Jest/unit checks are supplemented by runtime keyboard/screen-reader tests; Experience Builder preview alone is insufficient.

## Deployment and production constraints

Documented [LWR component support](https://developer.salesforce.com/docs/platform/exp-cloud-lwr/guide/get-started-components.html) and [DigitalExperienceBundle](https://developer.salesforce.com/docs/platform/api-metadata/references/meta-types/metadata-digitalexperiencebundle.html) are capability evidence. Later use an approved sandbox plus source-controlled metadata, validate matching site type/API version in target, then separately review domain, CMS/static assets, guest profile, authentication provider, credentials, email, permissions and publication/activation steps. Bundle deployment is not proof that all settings/secrets/content move automatically. Existing target-site customisations must be reconciled before deployment. No org, CLI install, sandbox, domain, licence or metadata was created/changed for 00B.
