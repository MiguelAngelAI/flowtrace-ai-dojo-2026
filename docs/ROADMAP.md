# Three-Day Implementation Roadmap

**T09 event update, 2026-11-21:** local packaging and clean installation pass; overall submission readiness is PARTIAL pending active form/registration checks, licensing/media clearance, hosted links and explicit publication/submission approvals. See [T09 evidence and checklist](T09_SUBMISSION_READINESS.md). No application change, push, merge, deployment or submission. Older notices below are historical snapshots.

**T08 event update, 2026-11-21:** two reset browser/SDK rehearsals pass against the unchanged T07 release. Local deliverables include 18 authentic screenshots, two raw recordings, a narrated 1080p product video and an editable eight-slide pitch. See [demo evidence, assets and limitations](T08_DEMO_READINESS.md). Human spoken rehearsal remains NOT RUN; T09 and publication have not started. Older notices below are historical snapshots.

**T07 event update, 2026-11-21:** local P0 release gates pass with 299 backend tests, 8 frontend unit tests, 25 actual Chromium tests, clean locked setup, security corrections and measured performance. See [release results and limits](T07_RELEASE_READINESS.md). Main remains unchanged. Public deployment/submission and T08/T09 are not started; older notices below are historical snapshots.

**T06 event update, 2026-11-21:** the bundled Orders, Payments and Inventory services now execute failing and corrected ASGI runs, import actual captures through REST, and produce a separate sandbox verification report. Real MCP and Chromium checks preserve evidence parity and imported `not_tested` semantics. See [execution, verification and limits](T06_EXECUTED_DEMO.md). Main is unchanged; T07 has not started. Older notices below are historical snapshots.

**T05 event update, 2026-11-21:** the standalone Next.js workspace consumes the shared REST engine with import, transaction graph, findings, exact evidence and Understand It. See [setup, real browser verification and limitations](T05_WORKSPACE.md). Main remains unchanged. T06 has not started; older notices below are historical snapshots.

**T04 event update:** shared REST and exactly three official-SDK stdio tools are implemented and tested against a fixed authenticated local backend. See [configuration, verification and limitations](T04_INTERFACES.md). T05 has not started; main remains unchanged. Earlier notices below are dated snapshots.

**T03 event update, 2026-11-20:** canonical transaction reconstruction passed on `codex/event-20261120`; see [executed T03 gates](T03_VERIFICATION.md). T04 is eligible only after a separate instruction and has not started. Main remains unchanged; prior notices below are historical snapshots.

**T02 event update, 2026-11-20:** canonical persisted intake passed on `codex/event-20261120`; see [actual T02 results](T02_VERIFICATION.md). T03 is eligible only after separate authorization and has not started. Main remains unchanged. Earlier status notices below are dated snapshots.

**Event status, 2026-11-20:** canonical T01 passed on `codex/event-20261120`; see [verification and limits](T01_FOUNDATION_RECORD.md). T02 and subsequent tasks have not started. Main remains unchanged; the task contracts below retain their scope and dependency order.

Status: proposed public-branch execution plan. Main contains documentation only. T01 was developed separately before the event; its historical completion and pending corrections do not constitute an accepted implementation on main. T02–T13 are not started. Dates and times use America/Costa_Rica (UTC−06:00). See [HACKATHON_RUNBOOK.md](HACKATHON_RUNBOOK.md) for the T00.5 branch/dependency gate.

User-specified event: Friday November 20, 2026 at 09:00 through Sunday November 22 at 23:59. UTC equivalents: November 20 at 15:00 through November 23 at 05:59. Public event publicity confirms the dates, but detailed eligibility/deadline/Marketplace requirements still need organizer confirmation. Do not treat this plan as organizer policy.

## Capacity and schedule

Plan approximately 27 required working hours, a 2-hour optional-or-repair slot, meal breaks, and overnight rest. Protect a 3h59m deadline buffer after the planned 20:00 packaging finish. Do not schedule all elapsed hours as productive coding time.

| Local window | Task and outcome | Gate / contingency |
|---|---|---|
| Fri 09:00–12:00 | Capture the actual event boundary; create a separate event branch from reviewed main; satisfy T01 there | G1: public branch has a tested foundation; private T01 is disclosed, not copied/merged; verify event rules early |
| Fri 12:00–13:00 | Break | No hidden implementation allocation |
| Fri 13:00–17:00 | T02 persisted bounded imports and evidence | G2: restart and provenance tests pass |
| Fri 17:00–20:00 | T03 correlation, workflow expectations, graph | G3: false-edge and ambiguous-ID tests pass |
| Fri 20:00 | Checkpoint | If G3 fails, remove all P1 commitments and use Sunday optional slot for repair |
| Sat 09:00–12:00 | T04 usable REST/MCP investigation | G4: real SDK client tool sequence and REST parity |
| Sat 12:00–13:00 | Break | — |
| Sat 13:00–17:00 | T05 independent visual investigation | G5: import → graph → finding → evidence browser journey |
| Sat 17:00–20:00 | T06 three-service failing/corrected demonstration | G6: actual local integration runs with verification evidence |
| Sat 20:00 | Scope freeze checkpoint | If G5/G6 fail, all P1 deferred; simplify styling and use three services only |
| Sun 09:00–12:00 | T07 regression, security, performance, fresh-start checks | G7: every mandatory automated check green; otherwise repair only |
| Sun 12:00–13:00 | Break | — |
| Sun 13:00–15:00 | One eligible P1 task, otherwise P0 repairs | G7 must remain green; default choose T11 wording/export or no extension |
| Sun 15:00–17:00 | T08 five-minute rehearsal and evidence capture | G8: reproduce failure, show uncertainty, demonstrate corrected test |
| Sun 17:00 | Engineering freeze | No new features; only release-blocking fixes with focused regression checks |
| Sun 18:00–20:00 | T09 packaging, eligibility delta, submission preparation | G9: exact deliverables ready; user handles or explicitly authorizes publication |
| Sun 20:00–23:59 | Deadline buffer | Verify authorized submission receipt; do not assume an upload happened |

If a task overruns its slot, its acceptance criteria remain unchanged. Reassign the optional slot first, then simplify UI polish and nonessential reporting. If more than that is needed, document an incomplete prototype; do not conceal missing P0 behavior. Do not spend the submission buffer on discovery breadth.

## Task contracts

### T01 — First deterministic investigation slice and baseline

- **Priority / effort / estimate:** P0 / High / 3h.
- **Dependencies:** T00 documentation; explicit implementation instruction. Before event work, record baseline per HACKATHON_PROGRESS.
- **Objective:** Prove that one real payload and contract produce a traceable finding without any model.
- **Implementation scope:** Inspect tools/runtime; establish local Git tracking if still absent; record pre-event state before new code; select/pin Python, validator, SDK and frontend compatibility versions. Create backend project, minimal Pydantic event/evidence/finding models and a pure `analyze_operation` slice. Add synthetic OpenAPI JSON, one complete failing request, valid and uncaptured-body controls. Check the SDK can be imported and create a basic local client/server tool round trip before locking its major version. Do not build the full UI here.
- **Acceptance criteria:** Missing currency produces a required-property finding with instance/schema pointers; valid payload produces no violation; uncaptured body yields insufficient evidence. Unsupported assertion keywords do not produce a pass. No hardcoded scenario IDs in rules. Baseline and selected versions are recorded.
- **Required tests:** Pytest paired invalid/valid/unknown bodies, schema serialization, internal-reference resolution and external-reference rejection; SDK compatibility smoke.
- **Deliverables:** Backend package/configuration, locked dependencies, first models/rule, fixtures/tests, setup note, baseline/progress entry.
- **Recovery:** Cap dependency investigation at 45 minutes; use one compatible pinned stable SDK line and document it. If the complete library adapter fails, narrow to the published payload profile, still using a real dialect-aware validator; do not replace parsing with fake results.

### T02 — Import to persisted evidence-backed case

- **Priority / effort / estimate:** P0 / High / 4h.
- **Dependencies:** T01.
- **Objective:** A case can ingest bounded evidence, survive restart, and explain every accepted/rejected record.
- **Implementation scope:** JSON/JSONL adapters, optional HTTP example and workflow JSON intake, manifest/service binding, redaction and source hashes, SQLite transactions/revisions, evidence retrieval and contract operation catalog. Add create/import/get/evidence REST routes with local token, Origin and Host guards. Keep raw source bytes out of persistence. Default data directory stays inside ignored project artifacts.
- **Acceptance criteria:** Counts and locators reconcile to source records; malformed JSONL does not erase valid records; repeated identical import is idempotent; revised inputs create a new immutable revision; restart retains sanitized results. Atomic failure leaves the previous revision unchanged.
- **Required tests:** D07, intake portions of D10/D12, database rollback/restart, duplicate keys, size/depth/record limits, redaction-before-write, evidence case isolation, invalid contract import.
- **Deliverables:** Intake/persistence slice, API routes, fixture manifest format, integration/security tests.
- **Recovery:** Keep one explicit mapping profile and JSON-only contracts; defer alias convenience, YAML, and archives. Correct provenance/persistence before proceeding to graph polish.

### T03 — Transaction reasoning and portable graph

- **Priority / effort / estimate:** P0 / Extra High / 3h.
- **Dependencies:** T02.
- **Objective:** Relate observed events without inventing causality and compare them to applicable expectations.
- **Implementation scope:** Transaction selectors/catalog, request/response pairing, parent links, candidate inference, selected contract matching, narrow workflow conditions, coverage/unknown/conflict outcomes, stable findings, normalized actual graph and escaped Mermaid projection, Technical explanation template.
- **Acceptance criteria:** D01–D06/D08–D09 expected memberships and supported edges match ground truth; failed payment does not create a false missing-Inventory violation. Every observed graph node has event evidence; missing data cannot become a fact. Repeated analysis is stable.
- **Required tests:** Identifier collisions, missing timestamps, skew, retries, environment partitions, ambiguous route matches, graph referential integrity, shuffled input ordering and renamed IDs, unsupported schemas and expected-source conflicts.
- **Deliverables:** Shared application analysis service, graph DTO/projections, rules/fixtures and correlation metric report from synthetic ground truth.
- **Recovery:** Remove optional heuristic candidates if they cannot pass precision tests, visibly report them unresolved, and record this scope change. Keep explicit identifier grouping and parent links. Never guess hops to complete the diagram.

### T04 — Same investigation through REST and MCP

- **Priority / effort / estimate:** P0 / High / 3h.
- **Dependencies:** T03; T01 SDK smoke.
- **Objective:** A real MCP client can load, investigate, and inspect the same persisted case as the web API.
- **Implementation scope:** Complete REST v1 routes/envelopes/pagination; official-SDK stdio adapter with three tools; allowlisted bundle loading; fixed backend URL and token; generated input/output schemas; semantic output parity.
- **Acceptance criteria:** Tool discovery and all three calls work through a spawned SDK stdio client; same revision yields identical finding/evidence/graph IDs as REST. Invalid inputs, unknown IDs, backend-down, and token failures return explicit errors. No arbitrary path/URL is accepted.
- **Required tests:** Real transport initialization/discovery appropriate to pinned SDK, schema validation, cursor/revision behavior, tool error propagation, stdout protocol purity, malicious bundle/path values, result parity.
- **Deliverables:** MCP entry point, client setup instructions, integration tests and recorded client/version compatibility.
- **Recovery:** Fix stdio and one desktop client before considering any remote transport. If no desktop client is available, demonstrate the SDK client and explicitly disclose that UI-host compatibility remains untested; do not invent a Marketplace install.

### T05 — Minimal standalone visual workspace

- **Priority / effort / estimate:** P0 / Medium / 4h.
- **Dependencies:** T04 and graph DTO from T03.
- **Objective:** A user completes an investigation without a terminal or AI chat interface.
- **Implementation scope:** Next.js/TypeScript setup and schema-aligned DTOs; local session token input; case creation/upload; operation list, transaction chooser, React Flow graph plus keyboard event list, findings and evidence/explanation panel. Show coverage, unknowns, revision and verification state. Add empty/loading/partial/error states.
- **Acceptance criteria:** R06 browser journey passes with D01 and D02; selecting an event/finding opens the correct evidence and contract source. Unknowns remain visible; data from an old selection is not mislabeled as the new transaction.
- **Required tests:** Playwright happy/error/unknown paths, escaped hostile labels, keyboard navigation, failed API response and stale selection, frontend type checking and build.
- **Deliverables:** Working local UI and e2e tests; no backend business rules in TypeScript.
- **Recovery:** Replace shadcn styling with native controls; simplify layout. Keep graph selection, evidence inspection, import and honest statuses. A static screenshot is not an interactive workspace.

### T06 — Executed failing and corrected e-commerce demo

- **Priority / effort / estimate:** P0 / High / 3h.
- **Dependencies:** T03–T05.
- **Objective:** Prove a real correction in an isolated integration flow and retain both executions as evidence.
- **Implementation scope:** Three FastAPI subapps/services, controlled Orders mapping defect, deterministic IDs/clock, real ASGI request/response calls, fixed synthetic data reset, failing/corrected runner and artifacts. Import generated observations through normal REST routes and write a separate local verification report from actual assertions, with returned case/revision IDs. Show that report beside the UI; do not add a trusted run-import or execution endpoint.
- **Acceptance criteria:** Defective Orders omits currency; Payments rejects; Inventory is not invoked. Corrected Orders forwards currency; Payments and Inventory succeed. Engine diagnoses imported actual outputs. Assertions, input/code digests, counts and exit status support only sandbox-scoped verification.
- **Required tests:** D01/D02 integration runs, rerun determinism, state reset, no outbound network, false verification report rejection, corrected input alone cannot claim code correction.
- **Deliverables:** Demo services/runner, generated sanitized evidence, repeatable run instructions, observed verification records.
- **Recovery:** Use in-process ASGI transport instead of three OS processes. Reduce to one payment defect and three services. Never hardcode analyzer conclusions or replace a failed run with a canned success report.

### T07 — Release gates, boundaries, and fresh-start reproduction

- **Priority / effort / estimate:** P0 / High / 3h.
- **Dependencies:** T06; tests already exist from prior slices.
- **Objective:** Establish a trustworthy P0 release candidate.
- **Implementation scope:** Run complete D01–D12 matrix; fix regressions; measure 5,000-event import/analysis and 200-event rendering; restart/clean-setup test; inspect absence of raw secrets, remote fetches and unsupported execution routes. Validate all evidence references and explanation assertions.
- **Acceptance criteria:** MVP_SCOPE P0 checklist passes; exact commands, environment, counts, durations and failures are recorded. No skipped security test is represented as passing. The app build and one Chromium journey pass.
- **Required tests:** Backend suite, actual MCP integration, Playwright, DTO/schema compatibility, malicious inputs, boundary limits, repeated deterministic runs, fresh dependency-lock install. Conditional P1 tests only if that P1 was implemented.
- **Deliverables:** Release test record, limitations list, corrected defects, clean-start instructions.
- **Recovery:** Use optional Sunday slot for repairs; cut all P1. If mandatory gates remain red, label release partial and state precisely what fails.

### T08 — Rehearse and capture an honest demonstration

- **Priority / effort / estimate:** P0 / Medium / 2h.
- **Dependencies:** T07 and any elected P1 checks.
- **Objective:** A five-minute narrative demonstrates useful analysis, uncertainty, and measured verification.
- **Implementation scope:** Follow DEMO_SCENARIOS script; rehearse from clean local state; capture screen recording/screenshots and command results; prepare an offline recording fallback. Identify pre-event versus event changes.
- **Acceptance criteria:** A fresh case is investigated on screen; clicking evidence resolves real locators; MCP returns matching facts; corrected test actually passes; missing-ID control yields uncertainty. Every shown feature exists in the recorded revision.
- **Required tests:** Full rehearsal twice with reset; compare artifacts to the release revision; rerun relevant checks only if fixes changed code.
- **Deliverables:** Demo script, recording, evidence manifest and truthful limitation slide/text if needed.
- **Recovery:** Use an accurately labeled recording from the current tested revision for live network/client failure; do not imply it is a live execution. Keep the standalone engine/UI demonstration available.

### T09 — Package and prepare submission

- **Priority / effort / estimate:** P0 / Medium / 2h.
- **Dependencies:** T08 and confirmed organizer delivery instructions.
- **Objective:** A reviewer can run the project and identify eligible event work.
- **Implementation scope:** Complete setup/run/troubleshooting notes; record dependency/license review and known limits; assemble baseline-to-final diff, test evidence, demo recording and concise pitch; check source tree for secrets and unrelated files. Prepare exact submission content and required links.
- **Acceptance criteria:** Clean clone/copy setup works; progress record links actual revisions/artifacts; pre-event documentation is disclosed; submission fields are ready. Submission receipt is recorded only after an actual authorized submission.
- **Required tests:** Packaging/file inventory, lockfile presence, final smoke on packaged content, no secret-bearing artifacts included.
- **Deliverables:** Local submission package and reviewable submission text; actual publication only if user separately authorizes it.
- **Recovery:** Prefer local runnable package/video if confirmed rules allow. Do not deploy or push to obtain a link without authorization; surface missing required external submission access early.

### T10 — Optional read-only FastAPI discovery

- **Priority / effort / estimate:** P1 / High / 3h; requires time saved before Sunday.
- **Dependencies:** T07 green, approved repository root, explicit P1 selection.
- **Objective:** Enrich the operation catalog with traceable source locations.
- **Implementation scope:** AST handling of literal `app`/`APIRouter` decorators, literal router prefixes and includes within scanned files, simple Pydantic scalar fields/required/default/Field bounds, local references only. Display model/constraint unknowns for imports, aliases, dynamic factories, validators or computed paths. Imported OpenAPI remains selected validation authority.
- **Acceptance criteria:** Supported fixture routes/models match expected file/line references; unsupported syntax is surfaced; no target code executes and no file outside roots is read.
- **Required tests:** Supported/unsupported AST fixtures, Windows path containment and reparse points, excluded secrets, bounded file count/bytes, contract/code conflict.
- **Deliverables:** Scanner adapter, catalog provenance UI and tests.
- **Recovery:** Remove scanner from release and retain imported OpenAPI discovery. Do not expand to another framework.

### T11 — Optional explanation levels and sanitized report

- **Priority / effort / estimate:** P1 / Medium / 2h.
- **Dependencies:** T07 green.
- **Objective:** Make one investigation understandable at different technical depths.
- **Implementation scope:** Beginner/Technical/Expert templates over the same assertions; downloadable Markdown or JSON report with citations and limitations, sanitized only.
- **Acceptance criteria:** All views preserve finding IDs, assertions, uncertainty and verification scope; exported evidence locators resolve in the case; secret scan passes.
- **Required tests:** Semantic invariant snapshots, escaping/redaction, UI level switch and report output.
- **Deliverables:** Explanation views and export; no model provider integration.
- **Recovery:** Ship the existing Technical explanation only; remove incomplete controls.

### T12 — Optional request builder, no HTTP execution

- **Priority / effort / estimate:** P1 / High / 2h.
- **Dependencies:** T07 green and explicit selection instead of another P1.
- **Objective:** Convert a selected operation into a safe, reviewable reproduction artifact.
- **Implementation scope:** Explicit environment binding, required parameters, auth placeholders, schema-checked synthetic JSON body, Bash cURL/body-file export, clear side-effect preview. Only the supported JSON operation profile.
- **Acceptance criteria:** D01 failure and corrected request can be generated without secret values or invented hosts; quotes/newlines cannot become injected commands. Generation performs zero network requests.
- **Required tests:** Command quoting/injection, unresolved environment/auth values, body schema checks, no network, no secret output.
- **Deliverables:** Request preparation UI/service and export tests.
- **Recovery:** Retain developer harness instructions; omit the request-builder feature. Do not add Execute as a shortcut.

### T13 — Optional expected-versus-actual graph

- **Priority / effort / estimate:** P1 / Medium / 2h.
- **Dependencies:** T07 green and explicit selection instead of another P1.
- **Objective:** Compare the declared workflow with observed evidence without fabricating hops.
- **Implementation scope:** Second graph panel from workflow declaration; observed/expected mapping, conditional/not-applicable/unknown labels and evidence access.
- **Acceptance criteria:** Failed payment makes Inventory condition false; missing logs keep expected steps unobserved; declared edges never become confirmed observed edges.
- **Required tests:** Graph semantic IDs, condition handling, missing evidence, visual selection and label distinction.
- **Deliverables:** Comparison view and focused e2e tests.
- **Recovery:** Keep textual expected/observed finding fields and actual graph only.

Integrated execution and richer baseline comparison have no scheduled implementation task in this event plan. A new task with security/acceptance gates is required before either begins; do not hide them inside T12 or T13.

## Exact next Codex task

On November 20, first capture the actual competitive baseline and verify branch state. Main has no T01 code; therefore the first engineering task on a new branch from main is **T01**, not T02. The private pre-event implementation remains untouched. Do not merge, cherry-pick or copy it into main/event work under the current restrictions. Rebuilding the foundation from the published specification requires a future explicit implementation instruction and disclosure of previous prototype/design experience; it does not establish eligibility by itself.

After that instruction, execute **T01 only**:

> Read AGENTS.md and the current planning/runbook documents. Verify the actual event baseline and separate event worktree. Implement T01 from the published specifications without copying or importing the private prototype. Disclose previous T01 work and prior design knowledge. Run failing, valid and insufficient-evidence controls plus the SDK smoke; pin tested dependencies. Report changed files, actual checks and incomplete behavior. Commit only reviewed task files locally after validation. Stop before T02; do not push, deploy, publish or claim a full application.

If additional engineering is authorized before November 20 at 09:00, record it as pre-event implementation and disclose it in the start baseline. Do not reclassify it as event work. T00.5 authorizes preparation only. T02 can start only after T01's acceptance tests pass on the selected event revision. No private test counts substitute for that gate.
