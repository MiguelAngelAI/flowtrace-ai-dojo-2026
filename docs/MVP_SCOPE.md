# MVP Scope and Delivery Gates

**T07 event update, 2026-11-21:** local P0 release gates pass with 299 backend tests, 8 frontend unit tests, 25 actual Chromium tests, clean locked setup, security corrections and measured performance. See [release results and limits](T07_RELEASE_READINESS.md). Main remains unchanged. Public deployment/submission and T08/T09 are not started; older notices below are historical snapshots.

Status: the public main branch has no implementation. Pre-event T01 work is preserved separately; T02–T13 remain planned. Target: one builder, three event days, approximately 27 hours of required work plus a 2-hour optional-or-repair slot. This is an aggressive estimate, not a delivery promise. The 62h59m event window is not 63 working hours. The public event branch must satisfy T01 before starting T02; earlier private results do not satisfy that branch's gate.

## P0 — Mandatory working product

| Capability | Smallest shippable boundary | Depends on | Acceptance |
|---|---|---|---|
| Evidence intake/persistence | JSON array and JSONL using one documented mapping; OpenAPI JSON; optional small workflow and HTTP examples; sanitized SQLite case state | Canonical models, limits/redaction | R01/R10/R11; source counts and pointers survive restart |
| API operation catalog | Imported OpenAPI 3.0.x/3.1.x, only the declared validation profile; method/path/schema/source view | Contract binding/validation | R02; unsupported constraints visible |
| Transaction investigation | Identifier groups, explicit dependency edges, ambiguous/unassigned cases, simple candidate inference | Normalized events | R03; no invented hops or merges |
| Contract diagnosis | Missing required fields, invalid body types and supported constraints, uncovered responses; factual error responses | Operation match and source evidence | R04/R05; valid controls have zero false violations |
| Expected behavior foundation | Contract-based expectations; optional tiny declarative workflow; textual discrepancy and unknowns | Selected expectation version | No unconditional Inventory expectation after failed payment |
| Understand It foundation | One deterministic Technical explanation | Finding schema | R08; cause/fix certainty cannot be overstated |
| Minimal MCP | `load_investigation`, `investigate_failure`, `get_evidence` over local stdio | REST backend | R07; same revision yields same facts as UI |
| Minimal web UI | Create/import, operation list, transaction selection, actual graph, findings, evidence inspector | REST + graph DTO | R06; usable without an AI client |
| Graph portability | One normalized graph; React Flow and safe Mermaid projection | Correlation | Same observed nodes/edges and uncertainty in both |
| Reproducible three-service demo | Orders, Payments, Inventory; one controlled defect, corrected rerun, ambiguous case | Full engine and harness | R09; execution evidence supports limited verification claims |
| Quality and handoff | Regression/security tests, fresh-run instructions, event progress evidence | All above | All P0 release gates below |

P0 does not require repository inspection, a natural-language chatbot, a model API key, a user-facing request executor, or automatic root-cause attribution. The AI integration is real MCP access to real engine results; the independent workspace uses deterministic explanations.

## P1 — Add only after P0 acceptance

Ordered by likely return per hour, not by marketing prominence:

| Feature | Timebox | Definition of success | Cut condition |
|---|---|---|---|
| Beginner/Expert wording and compact report export | 2h | Same assertions/evidence/status in all levels; redacted export reopens as text | Any changed facts or P0 regression |
| Safe request preparation and cURL export | 2h | R15; explicit environment, schema-checked synthetic body, quoted export, no execution | Missing injection/secret tests; incomplete parameters |
| Expected vs Actual side-by-side view | 2h | R13; expected nodes cannot appear as observed | Workflow state still ambiguous in UI |
| FastAPI AST discovery | 3h, only if earlier P0 work finishes early | R12; supported literal routes/model fields, line provenance, unknown dynamic constructs | Needs target import/execution or cross-framework support |
| Selected successful-baseline payload comparison | 2h | Explicit operation/field alignment, volatile-field ignore list, differences never automatically errors | Schema/version mismatch or unavailable bodies |
| Integrated fixed-local Test Lab | 4h minimum, default defer | R16 plus all execution security tests | No dedicated time for authorization/SSRF tests |

Do not stack these estimates into the mandatory schedule. The planned discretionary slot fits one of the first three features, or P0 repairs. Repository-aware discovery and execution are desirable but likely post-event work unless required work finishes materially early. Postman export is P2.

## P2 — After the MVP

XML/SOAP and hotel distribution adapters; OpenTelemetry spans as a native import; Postman Collections; Splunk/Datadog/Elasticsearch connectors; more frameworks and richer static analysis; continuous monitoring; assisted patch generation; remote authenticated MCP; team tenancy, RBAC, audit controls, billing and hosting. Each requires a new scoped design and paired positive/negative acceptance fixtures before implementation. None is presented as already supported.

## Dependencies and cut sequence

Critical path: **T01 contract-to-finding slice → T02 persisted intake → T03 transaction reasoning → T04 REST/MCP parity → T05 visual workspace → T06 verified local demo → T07 release gates → T08 rehearsal → T09 packaging**. Test fixtures grow with each slice; T07 is integration hardening, not the first time tests run.

If time becomes limited, cut in this order: fourth service and hotel scenario → integrated execution → source scanner → baseline comparison → extra explanation levels/export → side-by-side expected graph → generated cURL. Use native UI controls if styling consumes time. Retain the operation list, selectable actual graph, evidence links, deterministic validation, MCP parity, and failing/corrected/unknown controls.

Do not silently cut P0 or redefine a failed gate as complete. If P0 cannot pass, record the failing capability and submit an honestly labeled partial prototype if organizer rules permit. A fixture harness or a screenshot alone does not replace the engine or interactive UI.

## Release definition of done

- [ ] All R01–R11 gates pass on the documented machine; missing and unsupported data remain visible.
- [ ] D01–D12 mandatory scenarios pass, with exact expected findings/forbidden claims and no fabricated evidence references.
- [ ] Input permutations and renamed IDs/service bindings demonstrate that results are computed, not selected by fixture names.
- [ ] Every finding/evidence reference resolves in the same case and immutable revision.
- [ ] MCP schema discovery and real tool calls pass; semantic parity with REST is verified.
- [ ] Browser journey passes and a human can use the graph and evidence list with a keyboard.
- [ ] Security tests pass: cross-case access, upload limits, token/Origin/Host checks, reference fetching disabled, redaction, and output escaping. Conditional P1 gates pass only for shipped P1 features.
- [ ] Corrected integration test actually runs, with code/input/output digests and observed assertions. “Fixed” is scoped to that sandbox run.
- [ ] A clean setup reproduces the demonstration using locked dependencies and synthetic evidence; no real accounts or paid model calls are necessary for the engine/UI.
- [ ] Dependency versions, commands, test exit statuses, known limitations, and artifacts are recorded. No production/Marketplace/hosting claim is made without evidence.
- [ ] Initial baseline and material event changes are documented separately from pre-event planning.

## Quality ownership

The solo builder owns every gate. AI assistance may accelerate implementation but cannot waive tests or infer a pass. Each task in [ROADMAP.md](ROADMAP.md) has its own tests and fallback. A release record states which checks ran, on what revision, and whether they passed, failed, or were not run. Planning checklists remain unchecked until supported by actual results.
