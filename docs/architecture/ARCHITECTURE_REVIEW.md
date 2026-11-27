# Current architecture review — Salesforce-native

Milestone 00B, 27 November 2026. This supersedes the architecture decision of 12 November 2026. Approved stack: Experience Cloud, Salesforce custom objects, Flow, Apex and LWC. No org connection or implementation. Prior review preserved verbatim in [ARCHITECTURE_REVIEW_M00_SUPERSEDED.md](ARCHITECTURE_REVIEW_M00_SUPERSEDED.md); its Next.js/Django/PostgreSQL/Celery recommendations are historical and must not be followed.

## Verdict

**Approved and suitable at platform-design level, conditional at org/licensing/production level.** Salesforce can host public/member experiences and processes without external application infrastructure. Normalized records, relationship sharing and governor limits require licence verification and transaction/security proof. No org edition, entitlement, budget or deployed capability is verified. Sources: [SALESFORCE_SOLUTION_BLUEPRINT.md](SALESFORCE_SOLUTION_BLUEPRINT.md).

| Area | Classification | Finding / required evidence |
|---|---|---|
| Native platform boundaries | Approved and suitable | Experience Cloud/LWC, standard identity/custom business records, Flow orchestration and small Apex services. No separate backend/database stack. |
| Experience runtime | Requires clarification | Prefer enhanced LWR; prove Flow, identity, uploads, accessibility and metadata compatibility before template selection. |
| Edition/licensing | Potential architectural risk | External object needs exceed a presumed 10-object allowance. Exact SKU use rights, sharing, reports, staff/volunteer terms and economics need written confirmation. |
| Account/Contact/User | Requires clarification | Inventory existing model; secure verified linking, account-owner role prerequisites, mixed-DML recovery and supported SSO. |
| Data integrity | Approved and suitable | Restricted lookups/selective MD, unique keys, trigger/service invariants and versioned evidence. No PostgreSQL constraints carried forward. |
| Capacity concurrency | Potential architectural risk | Existing Participant mutex plus fresh counts; every writer follows protocol. Prove with simultaneous sandbox transactions. |
| Scheduling | Potential architectural risk | Participant locks across assignments, UTC/IANA/DST and overlap checks; external calendars advisory, provider saga separate. |
| Permissions/sharing | Potential architectural risk | OWD + CRUD/FLS + relationship policy. Sharing mechanisms licence-dependent; lookups do not grant access and proxies cannot evade entitlements. |
| Public/guest access | Potential architectural risk | Projection/summary allowlist only; API/file probing, synchronous withdrawal, expiry/cache policy must be tested. |
| Operating policies | Approved and suitable | Hybrid model, adult registration, separate mentor review, eligibility, both-party acceptance, configurable approval/caps/duration retained; TTL/closure details pending. |
| Matching | Approved and suitable | Versioned deterministic filters/scoring and reasons; no unnecessary AI; capacity rechecked under lock. |
| Flow/Apex boundaries | Approved and suitable | Simple journeys in Flow; critical state/permission/locking invariants in Apex; one primary entry per critical object. |
| Async/integrations | Potential architectural risk | Durable ledger, Queueable/scheduled recovery, bounded retries/ambiguity reconciliation; no exactly-once or external worker promise. |
| Brand/accessibility | Approved and suitable | Existing assets/tokens preserved; supported LWC hooks/wrappers and accessible controls; runtime/manual testing still needed. |
| Privacy/POPIA/audit | Requires clarification | Information Officer approves lawful basis/notices, retention/holds, sensitive scope and transfers; no paid Shield/extended history assumption. |
| Reporting | Approved and suitable | Internal programme-scoped dashboards/aggregates; restricted raw datasets isolated; external reports not baseline. |
| Cost/scale/backups | Requires clarification | Confirm object/storage/async/email/report/sharing limits, budget and independent restore RPO/RTO. Developer org is not production evidence. |
| Optional enhancements | Recommended future enhancement | Provider APIs/richer analytics only after security/reliability and separate approval; native video and AI outside baseline. |

## Stopping point

Six blueprint documents specify relationships, commands, state/permission invariants, tests and staged acceptance. This is an implementation plan with explicit gates, not authorisation to create metadata. First future step, only after approval: org/licence feasibility. Do not build on a guessed SKU or assume nonprofit eligibility removes costs.

See [IMPLEMENTATION_ROADMAP.md](IMPLEMENTATION_ROADMAP.md) for owners and acceptance criteria. Brand evidence/logo unchanged. No screens, metadata, installs, database, org access, deployment, commit or push. Stop after 00B.
