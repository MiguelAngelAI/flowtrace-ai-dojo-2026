# Hackathon Progress and Baseline Record

**T09 current event status, 2026-11-21:** T01–T08 implementation/release/presentation records are complete below. Local T09 packaging and clean-install checks pass; overall submission readiness is **PARTIAL**, pending actual form/registration, license/media clearance and publication approvals. See [T09 readiness](docs/T09_SUBMISSION_READINESS.md). This event branch contains implementation; main remains the published planning baseline. The older current-status sections below are dated historical snapshots.

**Current event record, 2026-11-20:** DAY1-STARTUP is completed; competitive baseline captured as **LATE_CAPTURE** at `2026-11-20T17:44:20.159143-06:00`. Work proceeds only in `codex/event-20261120` of the independent public repository. See [the captured baseline and engineering readiness](docs/EVENT_BASELINE_20261120.md). Earlier uncaptured/unpublished/main statements below describe their dated pre-event state. Public main is verified at `8fd506fccaa617f0dd47f9db4d455c5e695f044d`; it remains unchanged. T01 is now **completed on the event branch**; see [the T01 verification record](docs/T01_FOUNDATION_RECORD.md).

**T00.6 context, 2026-11-16:** this file preserves the original project history/disclosures. Statements below about earlier main SHAs, original worktrees, local audit artifacts and the historical personal-path blocker describe the original repository at those dates. This candidate is a separately authorized documentation snapshot with no inherited commits; no existing branch or commit was changed. See [PUBLIC_BASELINE.md](PUBLIC_BASELINE.md). T01 remains pre-event and private; the actual competitive baseline is still NOT CAPTURED. T00.6 adds no application implementation.

Project: FlowTrace AI (temporary name). Timezone: America/Costa_Rica (UTC−06:00).

## Current status

**This `main` branch contains the T00 planning baseline, protective `.gitignore`, and documentation of this separation only.** T01 was implemented before the event on 2026-11-16 and is preserved in local backup branches; it is absent from this branch and its ancestry. This separation does not erase prior work or change its eligibility. T02–T13 remain planned and unstarted. No publication, deployment or submission was performed. See the separation record below for the exact local state.

The initial 2026-11-15 inspection found an empty working directory at the original project root, with zero entries and no Git repository in this directory or its ancestors. No existing repository files required preservation. This is a historical observation; future sessions must inspect current state again. T00 did not initialize Git, install dependencies, push, or deploy.

## Pre-event work

| Local date | Task | State | Actual work | Engineering credit |
|---|---|---|---|---|
| 2026-11-15–16 | T00 — product and technical blueprint | Planning documents completed; local document audit passed | Read user brief, inspected empty workspace, consulted primary technical/product sources, wrote and reviewed nine planning documents | None: pre-event planning, not application implementation |
| 2026-11-16 | T01 — first deterministic slice and subsequent pending correction | completed in the historical T01 record; correction preserved without revalidation here | Existing code, tests, locks and pending changes preserved locally; absent from main | Pre-event implementation; exclude from event implementation credit |

T00 deliverables:

- `docs/PRD.md`
- `docs/ARCHITECTURE.md`
- `docs/INVESTIGATION_ENGINE.md`
- `docs/MVP_SCOPE.md`
- `docs/ROADMAP.md`
- `docs/DEMO_SCENARIOS.md`
- `docs/PRODUCT_POSITIONING.md`
- `AGENTS.md`
- `HACKATHON_PROGRESS.md`

At the T00 planning baseline, external research informed proposed choices, not compatibility verification, and no package versions had been installed/tested. Later pre-event T01 installation and verification records are preserved separately. No market demand, revenue, organizer approval, Marketplace acceptance or buyer interest has been validated.

## Event boundary and eligibility

Per the user's brief: start **2026-11-20 09:00 −06:00**, deadline **2026-11-22 23:59 −06:00**; only progress during the event is evaluated. Projects may pre-exist. Treat these detailed eligibility rules as user-provided until confirmed with the organizer. The public [Dojo page](https://www.trydojo.io/) advertises the event dates but is not a substitute for the full submission rules.

UTC boundary: start 2026-11-20 15:00Z, deadline 2026-11-23 05:59Z. Event-start baseline has **not** been captured. Do not label the T00 document inventory as the event-start Git baseline.

## Initial baseline recording procedure — NOT YET EXECUTED

Perform immediately before the first event code change; if earlier implementation is authorized, record that separately and capture a new boundary snapshot at event start.

1. Record actual local timestamp and UTC equivalent, event rule reference and host/runtime versions. If starting late, use the actual time; never backdate.
2. Inspect workspace, parent instructions and Git state. Preserve dirty/untracked files. If Git is still absent, initialize only this workspace as part of the authorized implementation task and review `.gitignore` before staging anything. Exclude secrets, local DBs and real evidence.
3. Record current commit, branch, clean/dirty state, tracked diff, untracked inventory and relevant file SHA-256 hashes. If there is no commit, explicitly record `no commit` and use a complete reviewed file manifest. Do not record fictitious commit IDs.
4. Preserve pre-event documentation and any pre-event code as the baseline. A local baseline commit/tag is useful when within the authorized engineering task; inspect/stage only reviewed files. No remote push is implied. Never use broad staging that might include secrets.
5. Record which commands actually work at baseline, test outputs if any, screenshots if an application already exists, and limitations. For this planning-only state, “no executable application; application tests not applicable” is correct.
6. Save a sanitized baseline artifact under future ignored `artifacts/hackathon/baseline/`; put its inventory/digests and reference in this file or a reviewed tracked evidence record. Do not publish a private artifact path as a reviewer-accessible link. Assemble a sanitized copy in the submission package later.
7. At event end, compare baseline and final tracked changes, include new/untracked artifacts intended for delivery, and identify pre-event versus event contributions. Filesystem modification times alone are not reliable proof of eligibility.

Suggested read-only capture commands once Git exists: `git status --short`, `git rev-parse HEAD`, `git diff --stat`, `git diff --name-status`, and `git ls-files --others --exclude-standard`. On Windows use `Get-FileHash -Algorithm SHA256` for the reviewed file inventory. These are suggested procedures, **not commands claimed to have run for an event baseline**.

## Event task ledger

| Task | Priority | Status | Evidence |
|---|---|---|---|
| T01 first deterministic slice + baseline | P0 | completed on event branch; main unchanged | [105 passing tests, fresh wheel reproduction and real SDK smoke](docs/T01_FOUNDATION_RECORD.md); private pre-event work remains separately disclosed |
| T02 persisted bounded imports | P0 | completed | [T02 results](docs/T02_VERIFICATION.md) |
| T03 correlation and graph | P0 | completed | [T03 results](docs/T03_VERIFICATION.md) |
| T04 REST/MCP parity | P0 | completed | [T04 interfaces/results](docs/T04_INTERFACES.md) |
| T05 visual workspace | P0 | completed | [T05 workspace](docs/T05_WORKSPACE.md), [refinement](docs/T05_UI_REFINEMENT.md) |
| T06 executed synthetic demo | P0 | completed | [T06 results](docs/T06_VERIFICATION.md) |
| T07 release gates | P0 | completed | [T07 release evidence](docs/T07_RELEASE_READINESS.md) |
| T08 rehearsal | P0 | completed; human spoken rehearsal not run | [T08 evidence](docs/T08_DEMO_READINESS.md) |
| T09 packaging | P0 | in_progress; local preparation complete, submission readiness PARTIAL | [T09 package/checklist](docs/T09_SUBMISSION_READINESS.md) |
| T10 FastAPI AST discovery | P1 | planned; unscheduled unless ahead | None |
| T11 explanation levels/report | P1 | planned; candidate for one optional slot | None |
| T12 request builder/export | P1 | planned; alternative optional slot | None |
| T13 expected/actual graph | P1 | planned; alternative optional slot | None |

No P1 task is committed for delivery. Integrated HTTP execution, Postman export, hotel XML and production deployment are not scheduled.

## Dated milestone template

Copy this template for actual work. Do not fill evidence fields with expected outcomes.

```text
Milestone ID / task ID:
Phase: pre-event | event | post-event
Started at (America/Costa_Rica, with offset):
Finished at (America/Costa_Rica, with offset), or still in progress:
Status: planned | in_progress | blocked | completed | cut
Objective and acceptance gates:
Baseline/revision before work:
Changed files and reason:
Final revision or reviewed file digest manifest:
Commands/checks actually run:
Results: PASS | FAIL | NOT RUN, exit codes and counts where measured:
Observed behavior / screenshots / run artifact references:
Evidence and verification scope:
Limitations, failures, unresolved assumptions:
Scope decisions and reason for cuts:
Pre-event dependencies reused:
Next task and any user authorization needed:
```

## T00 documentation audit

Audit date: 2026-11-16, using the current client date in America/Costa_Rica. Planning began with the 2026-11-15 client date; the session crossed the date boundary.

Executed a local PowerShell document audit using `Get-ChildItem`, `Test-Path`, Markdown link/fence matching, and `ConvertFrom-Json` on JSON examples. Result: exit code 0; all nine requested files exist; nine files total; zero non-Markdown files; zero broken local links, unbalanced fences or invalid JSON examples. Reviewed scope/API/engine/task consistency; corrected baseline comparison to P1 and clarified that P0 verification evidence comes from executed harness reports, not uploaded claims or an execution endpoint.

Application tests, SDK compatibility checks, benchmarks and demo executions: **NOT RUN during T00 — no implementation existed in that inspected state**. No engineering acceptance gate is marked complete. Document checks are rerun after final edits before delivery.

## Submission record — NOT SUBMITTED

Organizer rules URL/reference: pending confirmation.

Required delivery format: pending confirmation.

User authorization for external submission/publication: not provided in T00.

Final revision and sanitized package digest: not available.

Submitted at / receipt / public URL: not available. Record only after observing an actual authorized submission.

## T00-R1 — Independent blueprint review

Date: 2026-11-16 (America/Costa_Rica; client date). Phase: pre-event. Status: completed (review only).

Objective: compare the reported T00 outcome with the nine workspace documents and identify delivery risks before authorizing engineering.

Observed baseline: nine Markdown files; no application files in the inspected workspace; `git status --short` returned exit 128 because this directory is not a Git repository. No revision exists for this review. No Git initialization or dependency installation was performed.

Checks executed: PowerShell recursive Markdown inventory, local Markdown link resolution with `Test-Path`, code-fence balance, JSON fenced-example parsing with `ConvertFrom-Json`, and roadmap task-heading count. Audit exit code 0: 9 Markdown files, 6 local links checked, 2 JSON examples parsed, 13 task headings, 0 structural errors. Read the planning documents and repository instructions for semantic review. Application tests, SDK compatibility, performance and demo execution: NOT RUN — no implementation exists. External organizer rules and current dependency documentation were not revalidated in this review.

Findings pending design decisions:

- Delivery risk: the 27 required hours include dual OpenAPI dialect handling, persistence/security, correlation/workflows, two graph projections, REST/MCP and browser tests. T03 allocates 3h and T05 4h. These remain estimates without implementation evidence; existing P1 cuts do not reduce this mandatory workload.
- Contract selection: the engine requires operator-selected applicable contracts and conflict handling, but REST v1 and the import manifest do not explicitly define how a selection is submitted or changed and how that change creates a reproducible revision. Define this before T02/T03; this is a specification gap, not an observed implementation defect.
- Performance gate: the documents require import plus analysis of 5,000 events within 10 seconds while an analysis graph is limited to 200 events. Specify transaction distribution and whether the timer includes one selected transaction or all transaction analyses before claiming this gate passes. These bounds can coexist, but the benchmark workload is currently underspecified.

Changed file: HACKATHON_PROGRESS.md only, to preserve the review record. Product scope and acceptance gates were not changed. Next step: resolve the documented planning gaps within an explicitly selected task; T01 remains planned and has not been started. Review completion is not engineering acceptance or authorization to publish.


## T00-T01-SEPARATION — documentation-only main and local T01 backup

Phase: pre-event. Status: completed (local preparation and verification only).
Started/captured at: 2026-11-16T01:47:10.156515-06:00 (America/Costa_Rica, UTC-06:00).
Objective: prepare a T00-only main while preserving every existing T01 commit and pending file, without publication or destructive changes.

### Observed baseline and preservation

- Original branch: `main`; HEAD: `2c9ae0f4bd05e54c2b42319c95cfa19dea4eb7c6`.
- Six modified tracked files, six untracked files, no staged changes and no configured remotes.
- Baseline T00 commit: `e69fa9990fa5c4f7832775570d2e4e4bdf6d5134`, originally committed at 2026-11-16T01:18:13-06:00. Its ten files are the nine planning documents plus protective `.gitignore`.
- Original T01 implementation: `32db00a635e3deaee6162cbad020ce62f0a0cafd`, 2026-11-16T01:30:03-06:00. Original verification record: `2c9ae0f4bd05e54c2b42319c95cfa19dea4eb7c6`, 2026-11-16T01:30:17-06:00. These commits and dates remain unchanged.
- Local backup branch: `codex/backup-t01-pre-event-20261116`, snapshot `4d153836b1d6037c7d24a5bcc2f2d0877c02dec7`. This new preservation commit includes the twelve pending files and a snapshot-only progress entry, with the original T01 HEAD as parent. It does not claim new engineering or a new test pass.
- Original working branch renamed to `codex/t01-working-pre-event`. Its files, pending changes, index and HEAD were preserved. Renaming keeps the old branch history intact; no reset, rebase, amend or force update was used.
- Byte copies and SHA-256 manifest preserve all 41 tracked/untracked files plus five ignored run records. A local Git bundle preserves the backup commit and its full ancestry. Local backup directory: `.git/local-backups/t01-20261116-014710/` relative to the original workspace. These local artifacts are not public reviewer links.
- `main` was created from the original T00 baseline in the separate worktree `artifacts/t00-main/` within the original workspace. It adds only this updated progress record and a planning README.

### Attribution and limitations

T01 remains pre-event implementation, including its pending corrections captured today. If any of it is reused later, disclose that reuse; moving work between branches does not turn it into event-period work. The November 20 09:00 Costa Rica event-start baseline still needs to be captured at the actual event boundary. Detailed organizer rules remain unconfirmed; this Git operation makes no eligibility determination.

The original T01 record reports 66 passing tests; the pending cross-check reports 74. Those are preserved historical claims, not results rerun by this task. Application tests: **NOT RUN — this task changes only Git organization and documentation**. No application behavior was implemented or repaired. Environments and caches remain in place and are not part of the portable bundle. The backup is local to this device, not an off-device disaster-recovery copy.

No remote is configured, and no push, deployment, publication or submission occurred. A local branch name is not a remote privacy boundary: any later authorized publication must include only the reviewed `main` branch, never all branches or a mirror of this repository. Publication requires the user's explicit confirmation and destination.

Changed files: `README.md` (new planning entry point) and `HACKATHON_PROGRESS.md` on main; existing pending T01 files plus the preservation record in the local snapshot commit. Main's final commit is the commit containing this record; its identifier is captured in the local audit artifact and final task report.

Next step: user review of the prepared main and, only if requested, approval of a specific publication destination. No T02 work was started.

### Executed separation checks

Checked at: 2026-11-16T01:50:33.142912-06:00, America/Costa_Rica. Environment: Windows; Git 2.51.0.windows.2; Python 3.12.6.

- `git status --porcelain=v1`, `git log --format=fuller`, `git ls-tree`, `git worktree list`, and `git remote -v`: inspected actual state before changes. No remotes were configured.
- `git bundle verify` and `git bundle unbundle` with an isolated object directory: exit 0. Restored all four commits in the snapshot ancestry and compared all saved source blobs with the captured files. This used the existing repository, not a newly initialized repository.
- `py -3.12 .git/local-backups/t01-20261116-014710/verify_separation.py` from the original workspace: exit 0, PASS. All 41 original files and five run artifacts retain their SHA-256 hashes; the original index and pending Git status are unchanged.
- Documentation audit: PASS; 11 main files (10 Markdown and `.gitignore`), 15 valid local links, two valid JSON examples, 13 roadmap task headings and balanced code fences.
- `git diff --check` and `git diff --cached --check`: exit 0. Every commit inspected in main's reachable history contains documentation and `.gitignore` only; no T01 commit is reachable. The verification script also reruns this assertion after committing the final documents.
- Initial audit attempt: exit 1 because one audit read used Windows cp1252 for a UTF-8 document. Corrected the audit to specify UTF-8; the rerun passed. No source content needed correction for that error.
- Application tests, release suite, demo, push, deployment and submission: NOT RUN; outside this documentation and Git organization task.

Local machine-readable results and final revisions: `.git/local-backups/t01-20261116-014710/audit.json` and `final-state.json`, relative to the original workspace. These are local records, not public evidence links.


## T00.5 — Pre-hackathon release readiness

Date: 2026-11-16 (America/Costa_Rica, client date). Phase: pre-event. Status: documentation preparation completed and pre-commit audit passed with the known historical publication blocker; no engineering task completed by this work. Final ref/preservation checks are recorded after the local commit.

Original main: `c84c3b0f66718d55b388e263130108ed4d3f0d1c`. Preparation branch: `codex/t00-5-release-readiness`, created from that commit in the existing T00 worktree. Only documentation and protective ignore rules are changed. After successful validation, main advances by a normal fast-forward; no existing commit is rewritten. The final SHA is the main commit containing this record and is recorded in the local final-state artifact and task report.

Preservation checks compare the original working branch/HEAD, dirty status, index digest, all 41 tracked/untracked working files, five prior run artifacts and 58 existing backup files. The original working directory remains on `codex/t01-working-pre-event`; the backup reference remains `4d153836b1d6037c7d24a5bcc2f2d0877c02dec7`. No implementation was copied, merged, cherry-picked, changed or published. Historical T01 test reports remain historical; application tests were not rerun for this documentation audit.

Prepared artifacts: concise README; expanded `.gitignore`; runbook, task queue, baseline procedure, submission requirements, publication procedure and release audit; five reusable T01–T05 prompts. Updated stale branch-scoped status wording, documented the T01 prerequisite before T02, and clarified existing contract-selection and performance-test semantics. These are specifications, not features.

Publication finding: a personal absolute path was removed from the current progress file, but remains in two reachable historical versions. No history rewrite was performed. Normal main publication is blocked pending explicit review/acceptance of that historical disclosure or a separately approved independent sanitized snapshot. No credential values are included in the audit report. No license was added.

GitHub CLI was not found; connected GitHub identity and a saved Git Credential Manager account were verified, but Git push authorization remains untested. No remote exists, no repository was created and no push/deploy/submission occurred. Full organizer requirements remain unresolved. See [release audit](docs/T00_5_RELEASE_AUDIT.md), [publication readiness](docs/PUBLICATION_READINESS.md) and [submission requirements](docs/SUBMISSION_REQUIREMENTS.md).

The actual November 20 competitive baseline remains NOT CAPTURED. The first event action is that capture, followed by T01 on a separately authorized event branch from reviewed main; T02 is gated on that branch's accepted T01. No prepared prompt was executed.

Executed document/integrity audit at 2026-11-16T02:12:03-06:00: exit 0, 22 files, 99 local links, two JSON examples, 13 roadmap/queue tasks, five prompts and 40 ignore probes. All original file/index/status/backup comparisons passed. Current-tree scan has no findings; two historical personal-path versions remain. An initial audit required explicit provenance wording in three prompts; clarified and rerun successfully. Actual application tests: NOT RUN. The same audit is rerun after final edits and main's local fast-forward.


## DAY1-STARTUP ? competitive workspace and readiness

Phase: event. Status: completed for startup only. Baseline captured at `2026-11-20T17:44:20.159143-06:00` (`LATE_CAPTURE`); startup report prepared at `2026-11-20T17:46:04.439357-06:00`. No application functionality was implemented.

Starting main: `8fd506fccaa617f0dd47f9db4d455c5e695f044d`. Initial event branch: `codex/event-20261120`, worktree `artifacts/event-20261120` relative to the clean repository, initial HEAD identical to main. Both initial snapshots were clean with 23 documentation/ignore files. Actual public tree and remote main match; no remote is configured locally.

Changed tracked files on the event branch: this progress record, `PUBLIC_BASELINE.md` context notice, and `docs/EVENT_BASELINE_20261120.md`. They preserve actual timing, environment, pre-event disclosure and the T01 handoff. A reviewed local documentation commit records startup; its SHA is reported separately rather than embedded self-referentially. Main and all original private work/backup references remain unchanged.

Checks: Git identity/history/inventory/object isolation and integrity, remote main/tree comparison, environment version commands, and SHA-256 manifests passed. Final link/secret-pattern/scoped-diff/preservation checks are captured in the local verification artifact. Application tests, SDK smoke and demo: NOT RUN ? no implementation on this branch; private historical results do not satisfy T01 acceptance.

Python 3.12.6, pip 25.1.1, Node 22.20.0, npm 10.9.3, Git 2.51.0.windows.2 and Corepack 0.34.0 are available. uv/pnpm are absent and optional. Exact dependency selection/locks/compatibility remain T01 work. W32Time is unsynchronized; GitHub HTTPS response dates corroborated the clock within a second. This late snapshot does not reconstruct 09:00.

The November 16 private T01 prototype and pending corrections remain explicitly disclosed and outside the clean repository. No private code or history was imported. Detailed organizer eligibility/submission/licensing confirmation remains open. No push, deployment, merge or publication occurred during startup.

Next action: obtain an explicit instruction to execute only [T01_FOUNDATION.md](docs/prompts/T01_FOUNDATION.md) in this event worktree. Recheck state, implement from the published specification, run the required real tests and SDK smoke, then make a reviewed local commit. Stop before T02. Startup completion is not T01 completion or authorization to execute it now.


## T01 - Deterministic Foundation on the competitive branch

Phase: event. Status: completed within canonical T01. Started at `2026-11-20T17:52:39.554895-06:00`; verified record prepared at `2026-11-20T18:08:17.152917-06:00`, America/Costa_Rica. Base event revision: `8d1b0c5f3f8932eb45b4f61a8bfc93e64fc07526`; competitive main remains `8fd506fccaa617f0dd47f9db4d455c5e695f044d`.

Implemented backend packaging; strict minimal Pydantic models; immutable in-memory JSON evidence with source/locator/excerpt digests; deterministic one-operation OpenAPI 3.0/3.1 validation; valid/invalid/unavailable distinctions; local-only bounded references; explicit unsupported coverage; original-schema finding pointers; synthetic controls and a real official MCP SDK subprocess smoke. No scenario IDs select diagnoses. Fix verification remains `not_tested`.

Changed files include `pyproject.toml`, version markers, a hashed Windows/Python dependency lock, `backend/flowtrace/`, `tests/`, three diagnostic/SDK scripts, the [T01 record](docs/T01_FOUNDATION_RECORD.md), [sanitized verification manifest](docs/evidence/T01_VERIFICATION.json), and current-context notices in README, PUBLIC_BASELINE, architecture, engine, scenarios and roadmap documents. A normal local commit contains the reviewed files; its final SHA is reported after commit. No existing history is amended.

Executed checks: development Pytest **105 passed**, zero failed/errors/skipped; fresh hash-locked offline dependency installation and project-wheel Pytest **105 passed**; `pip check` passed in both environments. Standalone official MCP 2.3.0 smoke passed over actual stdio subprocess pipes with discovery, generated schemas, typed 41-to-42 round trip and invalid-input rejection; protocol `2026-07-28`. Saved invalid/valid/uncaptured controls produced respectively issues_detected/no_issues_in_supported_checks/insufficient_evidence. Actual commands, versions, suite metadata and code/fixture/config SHA-256 hashes are in the linked verification record; raw local run artifacts are ignored under `artifacts/t01/` and are not public evidence links.

Failures addressed: initial generated test bytes-literal encoding error; offline tests blocked a meta-schema retrieval attempt caused by a directional validator extension losing the library's offline schema-check override; default-response reference traversal, unsupported custom-dialect classification and an invalid path-template test fixture were corrected. All final checks passed without weakening the no-network guards. The 105-test runs are repetitions of the same suite, not 210 unique tests.

Pinned/tested selections: Python 3.12.6; Pydantic 2.14.4; document/schema validators 0.9.0; jsonschema 4.26.0; referencing 0.37.0; MCP/mcp-types 2.3.0; Pytest 9.2.0; AnyIO 4.16.0; setuptools 84.2.1. Future frontend selection is Next.js 16.4.6 with React/React DOM 19.3.1 on Node 22.20.0; registry engine/peer metadata checked, UI build NOT RUN.

Pre-event disclosure: a separate November 16 T01 prototype and prior design knowledge exist. That private prototype was not accessed, copied, merged, cherry-picked or used as a dependency in this task. Work stayed in the competitive worktree; main was not modified. No push, merge, deployment or publication occurred.

Limits: one-operation sanitized JSON-body analysis only; no general import/redaction pipeline, persistence, workflow/correlation, REST product API, product MCP tools, desktop-host verification, UI, three-service execution, performance benchmark or full OpenAPI conformance. Redacted/unsupported bodies are conservatively unknown; private historical tests provide no event acceptance credit. Organizer eligibility and delivery rules still require confirmation.

Acceptance: **PASS for T01**. The full MVP/release gates are NOT RUN and are not implied. Next task is canonical T02 only after a separate user instruction. Stop after this local T01 commit/report.


## T02 - Persisted Evidence Intake on the competitive branch

Phase: event. Status: completed / PASS for canonical T02. Implementation snapshot recorded at `2026-11-20T18:22:42.844709-06:00`; verified record prepared at `2026-11-20T18:38:46.242616-06:00`, America/Costa_Rica. Starting accepted T01: `9d96f933b653564de7c082d5958b0c5c5c5cbb13`; branch `codex/event-20261120`. Main remains `8fd506fccaa617f0dd47f9db4d455c5e695f044d`. The worktree was clean, its independent public/event ancestry verified, and all 105 T01 tests passed before implementation.

Implemented strict JSON/JSONL/example/workflow manifests and one documented mapping; bounded in-memory multipart; redaction before any persistence; original/sanitized hashes and exact source locators; SQLite atomic immutable revision snapshots; idempotency and revisioned automatic/explicit/unresolved contract selections; operation catalog and scoped evidence retrieval; create/import/get/evidence/operations REST routes with token, exact Host/Origin, bounded inputs and safe error envelopes. Persisted single-operation T01 projections retain observation and contract provenance; root evidence participates in analysis identity to distinguish records in one file. No correlation, product MCP tools, frontend, LLM, connectors or target execution was implemented.

Changed code: `backend/flowtrace/adapters/{evidence,intake,redaction,sqlite}.py`, `application/{analyze,intake}.py`, `domain/{models,intake}.py`, `api/`; dependency manifests/lock; `tests/test_intake.py`. Documentation: [T02 protocol](docs/T02_INTAKE.md), [verification record](docs/T02_VERIFICATION.md), [machine-readable code/test manifest](docs/evidence/T02_VERIFICATION.json), current-context README/architecture/engine/roadmap/scenarios notices and this ledger. A normal local commit records the reviewed task; its SHA is reported after committing, without amending history.

Actual verification: final development suite **195 passed**, zero failed/errors/skipped (105 original plus 90 T02 tests); fresh offline hash-locked installation of 48 dependency wheels and non-editable project wheel, **195 passed** again. Both `pip check` runs passed. Standalone actual official MCP 2.3.0 stdio smoke passed discovery, generated schemas, typed call and invalid input rejection. New tests execute real temporary SQLite, a separate Python-process restart, rollback after actual writes, writer contention, ASGI multipart/API routes, case/revision isolation, cursor scope, source hashes, persisted finding references, secret-sentinel exclusion and disk-spool prohibition. Exact commands/exit codes and limits are in the verification record; raw artifacts are ignored under `artifacts/t02/`.

Intermediate suites passed at 165 and 182 tests. A later run had 194 passed/one failed due to duplicate keyword arguments in the test helper for a missing-service contract; corrected the helper, then executed all 195 in both final environments. Review also tightened annotation-versus-constraint redaction and duplicate-import source metadata. No failed attempt is represented as a passing gate.

Dependencies: added FastAPI 0.165.0 and annotated-doc 0.0.7; directly pinned existing Starlette 1.10.0, python-multipart 0.0.34 and Uvicorn 0.54.0. Other T01 locked versions remain unchanged. Python 3.12.6 and official SDK 2.3.0 remain verified. AI assistance was used for this event implementation and review.

Pre-event disclosure remains unchanged: a separate November 16 T01 prototype and prior design knowledge exist. Its implementation/history/environment were not accessed, copied, merged, cherry-picked or used as a dependency. No original repository/backup or main changes; no push, merge, deployment or publication. The late startup capture is not rewritten or credited as an on-time snapshot.

Limitations: explicit single mapping profile; no arbitrary log aliases/error/attribute/correlation-namespace adapter; conservative whole-capture unknown after redaction; no universal PII/secret detection, full OpenAPI validation, encrypted storage, retention/delete or performance claim. Full MVP gates, UI/browser/external HTTP listener, product MCP and three-service execution are NOT RUN. T03 dependency is ready, but T03 itself has not started and requires a separate instruction. Stop after this local T02 commit/report.


## T03 - Transaction correlation and flow reconstruction

Phase: event. Status: completed / PASS for canonical T03. Initial verified implementation snapshot: `2026-11-20T18:53:02.628522-06:00`; final code verification record: `2026-11-20T19:08:55.287466-06:00`, America/Costa_Rica. Started from clean accepted T02 `19d844f36d47a9357f54df21bfaca48300fefc60` on `codex/event-20261120`; all 195 prior tests passed before editing. Main remains `8fd506fccaa617f0dd47f9db4d455c5e695f044d`.

Implemented transaction catalog/selectors, explicit identifier-scoped membership, unique request/response pairing, parent relationships, optional configured inferred candidates, conflict/unknown reporting, selected-contract validation, conditional workflow evaluation, canonical actual graph, safe Mermaid and deterministic Technical explanations. Business logic stays in the shared Python engine; no new REST routes, product MCP tools, UI, LLM conclusions or T04 functionality. Read-only analysis recomputes from immutable T02 snapshots and preserves original observation/expectation provenance.

Changed code: `backend/flowtrace/domain/{transactions,correlation}.py`, `backend/flowtrace/application/transactions.py`, `tests/test_transactions.py`. Documentation: [semantics](docs/T03_TRANSACTIONS.md), [verification](docs/T03_VERIFICATION.md), [sanitized results/code hashes](docs/evidence/T03_VERIFICATION.json), current README/architecture/engine/roadmap/scenarios notices and this ledger. Existing T01/T02 implementation and dependency lock remain unchanged. A normal reviewed local commit contains this work; its SHA is reported after committing.

Executed acceptance: **253 unique tests passed** in development and the same **253 passed** against a freshly installed non-editable project wheel with the unchanged 48-package hash-locked dependency graph; zero failed/errors/skipped. This includes 195 regressions plus 58 T03 tests. Both `pip check` runs passed; standalone official MCP 2.3.0 real stdio smoke passed. Exact commands, JUnit data and scope are in the verification record; raw logs/wheels/metrics stay ignored under `artifacts/t03/`. Intermediate suites also passed; no failed test execution occurred.

Computed D01/D02 confirmed-edge metrics: 8 true positives, 0 false positives, 0 false negatives, precision 1.0, recall 1.0. These are exact synthetic fixture results (five request/response links and three parent links), not production accuracy or T06 execution. D03?D06/D08?D09 controls, unknown/ambiguous identifiers, retries/skew, conflicting traces/parents, cycles, span reuse, contract conflicts, unsupported schemas, provenance resolution, shuffled input and renamed IDs passed. Failed Payments makes conditional Inventory not applicable; missing/mixed response evidence makes it unknown, never an independently proven missing-service failure.

Review tightened trace-less bridges across conflicting traces, reused-span suppression, contradictory witnesses outside selected membership, relation-specific conflict handling, separate missing-step expectation IDs and explicit unmatched-request reporting. All final source changes were included in the final development and fresh-wheel test runs. No oracle data is read by engine code. Verification of fixes remains `not_tested`; imported reports cannot promote it.

AI assistance was used for implementation/review/executed tests. The separate November 16 pre-event T01 prototype and prior design knowledge remain disclosed. Its implementation/history/environment and original repository/backups were not accessed or imported. The actual LATE_CAPTURE startup record is unchanged and not credited as on-time work. No push, merge, deployment or publication occurred.

Limits: configured string business-key mapping only; conservative duplicate/retry/unknown handling; inherited body-only contract profile; no automatic clock repair, analysis cache, performance benchmark, browser rendering, product MCP or three-service execution. The full MVP/release gate remains NOT RUN. T04's dependency gate is ready, but T04 has not started and requires separate authorization. Stop after T03.


## T04 - Shared REST and MCP investigation

Phase: event. Status: completed / PASS for canonical T04. Started at `2026-11-20T20:33:58.595156-06:00`; final verification recorded at `2026-11-20T20:41:11.181360-06:00`, America/Costa_Rica. Starting clean event HEAD: `b5831962a5fe5f57ad6d7344b074e70f7537ee6f`; branch `codex/event-20261120`. All 253 T01-T03 tests passed before editing. Main remains `8fd506fccaa617f0dd47f9db4d455c5e695f044d`.

Implemented REST transaction catalogs/analyses, catalog-scoped signed pagination and first-page summaries, one atomic/idempotent allowlisted synthetic bundle, explicit isolated case deletion, shared transport DTOs and exactly three official SDK MCP tools. The stdio adapter forwards authenticated requests to fixed `http://127.0.0.1:8000` with proxies/redirects disabled and bounded responses; it contains no SQLite writer or duplicate analysis logic. Existing deterministic engine and dependency lock are unchanged. [Interface setup and actual commands](docs/T04_INTERFACES.md), [generated schemas](docs/evidence/T04_SCHEMAS.json) and [verification/code hashes](docs/evidence/T04_VERIFICATION.json) record the implementation.

Actual tests: **272 unique tests passed** in development and **272 passed** against a fresh non-editable project wheel installed with the existing 48-package hash lock. Zero final failures/errors/skips. Both pip checks passed. Real official MCP 2.3.0 client discovery found exactly load_investigation/investigate_failure/get_evidence; protocol 2026-07-28. All three tools executed successfully against a real temporary Uvicorn/SQLite backend, preserving case/catalog/analysis/graph/evidence data relative to REST. Six evidence references were retrieved. Wrong token, malformed input, cross-case/revision and unknown evidence, unsafe bundle/destination, stale/tampered/catalog-mismatched cursors, backend-down and stdout purity controls passed. Bundle failure rolled back actual writes; deletion preserved other cases and revision guards.

Initial interface run: 16 passed, one failed because actual SDK Python-side strict validation rejected a JSON list for the evidence tuple. Added only explicit wire array conversion (including configured candidate arrays), retaining strict semantic DTOs. The next interface run passed all 17 tests; two further atomicity/deletion controls produced the final 19 additions. Failed attempt is retained in the record; no fabricated success substituted for execution. Local raw run artifacts remain ignored under `artifacts/t04/`.

Changed files include the REST adapter, transport DTOs, backend bundle loader, thin MCP package, integration tests, setup/schema/verification docs, README/architecture/roadmap notices and this ledger. AI assistance was used for implementation, review and actual test execution. The separate November 16 pre-event prototype/design history remains disclosed; its private implementation, repository and backups were not accessed, copied or imported. The LATE_CAPTURE event baseline is unchanged. A normal reviewed local commit records T04; no existing history is rewritten.

Limits: SDK client compatibility verified, desktop client NOT RUN and no universal claim. Small synthetic bundle only; read-only recomputed analysis; no performance/UI/T06 service-run/full release claim. No frontend, remote MCP, hosted LLM or privileged execution. No push, merge, deployment, publication or submission. T05 dependency is ready, but T05 was not started and requires a separate instruction.


## T05 - Standalone visual investigation workspace

Phase: event. Status: completed / PASS for canonical T05. Started at `2026-11-21T16:58:32.0606774-06:00`; final verification record prepared at `2026-11-21T17:33:03.146993-06:00`, America/Costa_Rica. Starting clean event HEAD: `cdd71b5c37e836c1b9dda0d621479675974a4221`, branch `codex/event-20261120`. Before editing, all 272 T01-T04 tests passed in 55.75 seconds. Main remains `8fd506fccaa617f0dd47f9db4d455c5e695f044d`.

Implemented the standalone Next.js/TypeScript/Tailwind/React Flow workspace: memory-only token, create/open case, JSON/JSONL/OpenAPI/workflow imports and diagnostics, revisioned contract selection, bounded operation/transaction catalogs, selectable observed graph and keyboard event list, findings, exact evidence inspector and central deterministic Understand It. The UI consumes canonical engine results without diagnosis/correlation rules. It preserves source roles, root pointers, large numeric excerpts, uncertainty, coverage and not-tested fix verification. Context/generation guards prevent late responses from crossing selections; confirmed writes retain recovery after failed reads.

Only backend change: sanitized authentication errors become readable to already allowlisted browser Origin/Host combinations; unauthorized requests still return 403 without data. Five boundary regression tests cover it. Engine, SQLite semantics and Python dependency lock are unchanged. Changed files: `web/`, three schema/browser helper scripts, `tests/test_web_boundary.py`, the API boundary, ignore rules, [setup and full test report](docs/T05_WORKSPACE.md), [implementation plan](docs/T05_WORKSPACE_PLAN.md), [verification manifest](docs/evidence/T05_VERIFICATION.json), README/architecture/roadmap/scenario notices and this ledger. The local commit containing this record is reported after committing; existing history is not rewritten.

Actual final verification: clean locked npm install (95 packages), canonical schema drift check, TypeScript check and production build all passed. Frontend unit tests: **8 passed**. Real Playwright Chromium browser suite: **14 passed in 38.7 seconds** against production Next and disposable Uvicorn/SQLite; no successful API response was mocked. Backend: **277 passed in 50.48 seconds**, including all previous regressions and actual MCP SDK subprocess checks. `pip check` passed. `npm audit --json` reported zero vulnerabilities including development dependencies. All nine final commands exited 0; exact timestamps and hashes are in the manifest. A final unit-test review added a schema-valid selector control, followed by another successful 8-test unit run and type-check; no runtime code changed. Tests use synthetic evidence and temporary storage, never the operator database.

The browser assertions cover D01/D02 import-to-evidence provenance, partial JSONL and pagination, missing evidence, wrong token/backend failure, stale revisions and delayed responses, hostile labels, keyboard focus/return, responsive graph fit and confirmed-write recovery. Twelve real PNG captures and the actual HTML/JSON Playwright reports remain ignored under `output/playwright/` and `artifacts/t05/`; screenshot hashes are recorded. Desktop, mobile, graph, Understand It and contract evidence captures were visually reviewed. Automated axe found zero violations in the tested D01 state; sampled contrast pairs passed. This is not full accessibility certification.

Review corrections and failed attempts: source-role mislabeling, stale finding evidence, root-pointer display, numeric precision, contract-selection mode, recovery and focus behavior were corrected. Initial type errors and browser locator/UTF-8 failures were corrected. One browser run ended with 4 passed/3 failed/5 not run; later 12 passed, then the final strengthened 14 passed. A new mobile graph-resize assertion failed before its fix and passed afterward. The final command runner was interrupted between build and browser tests; it resumed from that point with earlier completed results preserved. No failed or interrupted gate is represented as passing. The final staged diff and scoped secret/path/link audits are recorded in the verification manifest.

Pinned frontend: Next 16.4.6, React/React DOM 19.3.1, React Flow 12.12.1, TypeScript 5.9.3, Tailwind 4.3.5, AJV 8.20.0, lossless-json 4.3.4, Playwright 1.65.1 and axe Playwright 4.14.0; exact transitive lock retained. Runtime: Node 22.20.0, npm 10.9.3, Python 3.12.6, Chromium 159.0.8154.6 on Windows. AI assistance and a read-only code-review agent were used; installed design, browser and accessibility skills informed implementation within the existing specification.

Pre-event disclosure is unchanged: the separate November 16 private T01 prototype and prior design knowledge exist. Its implementation/history/environment, original repository and backups were not accessed, copied, merged or imported. The actual LATE_CAPTURE startup record remains unchanged. Main was not modified. No push, merge, deployment, publication or submission occurred.

Limitations: Chromium/Windows only; manual screen reader, Firefox/WebKit, other operating systems, large-graph performance and T07 full-release checks NOT RUN. P0 English Technical explanations preserve engine wording. Dense mobile graphs may need zoom; the event list is the accessible alternative. Existing mapping/schema limits remain. Saved D01/D02 observations do not execute T06 services or verify a production fix. T05 acceptance passes; T06 dependencies are ready, but T06 has not started and requires a separate user instruction. Stop after the local T05 commit/report.


## T05 refinement - Product presentation and working controls

Phase: event. Status: completed / PASS for the user-authorized T05 follow-up. Record prepared at `2026-11-21T17:56:07.119611-06:00`, America/Costa_Rica, from clean `c97360932eb58319a7881a50c9df35518feba19e` on `codex/event-20261120`. The user requested a polished product with working visible features. Main remains `8fd506fccaa617f0dd47f9db4d455c5e695f044d`.

Refined case/session controls, type/spacing/surfaces, shared stroke icons, disclosure states and responsive layout. Understand It sits beside the observed flow on wide screens; selected findings retain exact engine pointers, keyword, provenance and uncertainty. Case ID copy has an honest, keyboard-selectable failure fallback. Evidence retry now restores focus and preserves Escape return. Graph ordering changes presentation only; it adds no events or causal edges. No backend, domain, persistence, dependency or lock changes.

Changed files: workspace components/CSS and icon component; browser tests/configuration; design and T05 setup notices; [refinement report](docs/T05_UI_REFINEMENT.md); [verification manifest](docs/evidence/T05_UI_REFINEMENT.json); this ledger. AI assistance, installed Impeccable/accessibility/browser guidance and a read-only code-review agent were used. A normal local commit records the validated changes; no history rewrite.

Actual final checks: canonical schema check, TypeScript and production build passed; frontend units **8 passed**; real Playwright **22 passed in 57.5 seconds**; full backend including official MCP subprocess checks **277 passed in 57.92 seconds**; pip dependency check passed; npm audit reported **0 vulnerabilities**. All eight final commands exited 0. New browser coverage includes graph zoom/pan/fit assertions, relationship inspection, keyboard retry, case copying/reopening/session switching, contract selection, operation/evidence pagination, custom redaction, clipboard rejection, reflow and example exclusion. Real local API/SQLite supplies every successful diagnosis.

Fifteen fresh screenshots and actual browser reports are saved separately under ignored `output/playwright/t05-refinement/` and `artifacts/t05-refinement/`. Original 12 T05 screenshot hashes remain unchanged. Rendered desktop/mobile/entry views were inspected; axe found 0 violations in the exercised D01 state, and selected text/UI contrast checks passed. Manual screen-reader and browser zoom operation were NOT RUN; CSS magnification and a separate 640px reflow viewport were exercised.

Review corrected hidden session instructions, clipboard fallback/freshness, retry focus, disclosure markers and insufficient fit/zoom assertions. Failed attempts were an expected initial copy-control test failure, a malformed synthetic test object preventing discovery, and console encoding stopping the runner after a successfully saved build. Corrections and final reruns are recorded; no failure is counted as acceptance. Earlier 20-test/five-test runs are repetitions, not additional unique tests.

Pre-event prototype and design knowledge remain disclosed; no private implementation/history/environment or original repository/backups were accessed or imported. LATE_CAPTURE remains unchanged. No push, merge, deployment, publication or submission. Limits remain Chromium/Windows, P0 Technical wording, inherited schema/mapping support and no full release/performance certification. T06 was not started. Stop after this local refinement commit/report.

## T06 - Executed failing and corrected integration demo

Phase: event. Status: completed / PASS for canonical T06. Initial clean-worktree checkpoint at `2026-11-21T18:14:32-06:00`; record prepared at `2026-11-21T18:31:51.959009-06:00`, America/Costa_Rica. Starting HEAD `c8163458fa1f784cc7fcf375954a863525bf7eae`, branch `codex/event-20261120`. Before editing, all 277 accepted T01-T05 backend tests passed in 47.50 seconds. Main remains `8fd506fccaa617f0dd47f9db4d455c5e695f044d`.

Implemented three minimal FastAPI sandbox services, actual fixed ASGI HTTP calls, capture of serialized request/response bodies and Content-Type, deterministic IDs/logical clock, explicit reset, controlled defective/corrected Orders mapping, ordinary REST intake and a separate local assertion report. No Investigation Engine, API, MCP adapter, SQLite semantics or UI application changes. The harness has no arbitrary target URL or credentials. `httpx2==2.16.2` is promoted from the existing hash lock to a direct dependency; no dependency version or lock hash changed.

Actual retained execution: `2026-11-21T18:28:44.111014-06:00` to `2026-11-21T18:28:44.683444-06:00`. D01 case `7c485ff79b26463c8d04f9122374939f` revision 1: full input arrives at Orders; the controlled mapping omits currency; Payments responds 422 MISSING_CURRENCY; Orders responds 502 PAYMENT_REJECTED; Inventory is not invoked. The engine returns one exact `/currency` required-property violation and two observed HTTP failures; the conditional Inventory step is not applicable. D02 case `9ff361899b3b4b16923dc23180e9dc18` revision 1: fresh reset and distinct run/trace; currency is forwarded, Payments and Inventory return 201, and Orders confirms. Stock changes from 10 to 9; zero false contract violations. Graphs contain four/six real nodes and three/five exact confirmed relationships; both downstream parents are Orders.

The pair report has 11 passing pair assertions, D01 15 execution plus 19 investigation assertions, and D02 18 execution plus 17 investigation assertions. D01's expected-failure test passes while its integration outcome remains failed. Only D02's separate local report establishes `passed / integration_flow` for this sandbox. Imported UI/MCP findings remain `not_tested / schema_only`. Correct input alone with defective code still fails. Forged report kinds/verification fields cannot grant trusted verification. Every graph source and contract finding resolves to actual captured source/expectation evidence with hashes.

Actual final checks: **292 backend tests passed in 49.75 seconds**, including all previous regressions and real SDK subprocess calls; frontend schema agreement, TypeScript and production build passed; **8 frontend units passed**; **22 Playwright regressions passed in 49.4 seconds**; **2 freshly executed T06 browser journeys passed in 10.3 seconds**. `pip check` passed. All nine final validation commands exited 0. A separate local wheel build passed and its five demo modules/direct dependency metadata were checked. The official MCP 2.3.0 client invoked all three existing tools for both newly executed cases with REST parity, resolving 21 and 28 evidence references; protocol 2026-07-28. Browser Chromium 159.0.8154.6 on Windows used real Next/Uvicorn/SQLite, with no successful API response mocked.

Changed files: `backend/flowtrace/demo/`, `scripts/t06_browser_backend.py`, two demo test modules, T06 Playwright test/config plus the existing config exclusion, `pyproject.toml`, [demo instructions](docs/T06_EXECUTED_DEMO.md), [plan](docs/T06_DEMO_PLAN.md), [full verification record](docs/T06_VERIFICATION.md), [reviewed execution extract](docs/evidence/T06_EXECUTION.json), [verification manifest](docs/evidence/T06_VERIFICATION.json), roadmap/scenario/README notices and this progress record. Complete local captures/database/report are ignored under `artifacts/t06/t06-acceptance-20261121/`. Five genuine screenshots and browser reports are under `output/playwright/t06/` and `artifacts/t06-browser/`; their hashes and independently executed case identities are recorded. Original T05 artifacts were preserved.

AI assistance, installed testing/verification guidance and an independent read-only reviewer were used. No critical/important review issue was found; actual Content-Type capture and complete browser evidence-set checks were strengthened before final runs. Failed attempts included an incorrect client-module name, Windows event-loop wakeup triggering a network guard, a wrong assumed REST envelope flag, a Playwright launcher path, selection inside a collapsed event list a TypeScript optional-array assertion and a screenshot Fit View locator. Screenshot capture now waits for readable graph scale after using the existing control; final type-check and both T06 journeys passed again. These are documented with their corrections; no failed/NOT RUN check is counted as acceptance. Staged diff, secret/path scan and local Markdown references were reviewed before the normal local commit; no existing history was rewritten.

The November 16 private prototype and prior design knowledge remain disclosed. Its implementation, history, repository, environment and backups were not accessed, copied, merged or imported. LATE_CAPTURE remains unchanged. No push, merge, deployment, publication or submission. Limits: one synthetic input and controlled mapping, unsigned local report, inherited engine support profile, official Python SDK/Windows Chromium only. T07 release/performance/fresh-install gates remain NOT RUN. T06 acceptance passes; T07 dependencies are ready but T07 is not started. Stop after T06.

## T07 - Release candidate, security and reproducibility

Phase: event. Status: completed / PASS for the documented local P0 gates. Record prepared at `2026-11-21T19:14:34.229810-06:00`, America/Costa_Rica. Initial worktree was clean on `codex/event-20261120`, expected HEAD `5c65b9ee77d9c9cb330a4ed28672e46721e171e5`. Baseline suite passed 292 tests before release corrections. Main remains `8fd506fccaa617f0dd47f9db4d455c5e695f044d`. Candidate identity is the local commit containing this record, with exact final SHA in the completion report and ignored `artifacts/t07/RELEASE_CANDIDATE.json`; tested source hashes and command/artifact evidence are in [T07_VERIFICATION.json](docs/evidence/T07_VERIFICATION.json).

Release-only corrections: sanitized official-SDK validation errors; rejected secret-bearing configured pointers before persistence; bounded complete/incomplete private-key scanning; non-backtracking route templates; non-executed OpenAPI defaults; indexed correlation while preserving off-selection conflicts; request-scoped preparation of identical contracts while each event's checks and provenance still run. Added negative controls, a real 200-event browser performance gate and a reproducible 5,000-event workload. No new product feature, UI redesign, P1 capability or dependency version was added.

Accepted fresh-environment backend suite: **299 passed in 51.50 seconds**, no failures/errors/skips. Schema agreement, TypeScript, production build and pip check pass; **8 frontend units pass**. Real Chromium browser suites: **22 passed in 50.5s**, **2 freshly executed D01/D02 passed in 10.5s**, **1 200-event graph test passed in 8.2s**. The graph gate measures the entire click-to-render time: **936.04ms** (419.71ms response, 516.33ms subsequent render), followed by real zoom and keyboard evidence inspection. A genuine screenshot was saved and inspected at `artifacts/t07/fresh/artifacts/t07/graph-200.png`. It contains synthetic evidence and no token. All final validation commands exit 0; no skipped check counts as a pass.

D01-D12 include supported/invalid/unknown contracts, exact evidence references, conservative correlation, malformed JSONL/idempotence, rollback/process restart, case/revision isolation, Host/Origin/authentication, path/URL/reference rejection, inert hostile text, stale selections and schema compatibility. Actual SDK 2.3.0 subprocess calls negotiate protocol 2026-07-28 and exercise all three tools, REST parity, sanitized failures, unavailable backend and stdout purity. Executed D01/D02 MCP evidence counts are 21/28. Saved-fixture confirmed-edge precision/recall are 1.0/1.0 for D01 (3 edges) and D02 (5), with zero false positive/negative edges; these are bounded synthetic metrics.

Fresh source copy used a new Python 3.12.6 venv, 48 hash-locked distributions and a non-editable project wheel; all 28 installed Python source modules match the candidate. npm ci installed 95 packages; Next production build and authenticated browser/API/SDK/demo paths passed. A separate PyPI download retrieved all 48 locked wheels and matched the tested wheelhouse. Operating system and Chromium were preinstalled, so this is not a clean-OS certification. The standalone final demo used run `t07-release`; D01 remains an expected failing integration, D02 passes the controlled correction, and imported analyses remain `not_tested / schema_only`.

Security/dependency review found no remaining blocking local-P0 defect. `httpx2==2.16.2` is the actual Pydantic distribution, not a typo: official metadata, lock/registry/wheel SHA and 32 installed source files agree. No dependency/lock change. PyPI metadata for all 48 pins lists zero advisories; npm audit reports zero vulnerabilities. Candidate scan hits were synthetic PEM markers and a fictional hostile-path test; no production credential/customer data or backup/database artifact was found in the reviewed candidate. This is not universal PII detection, a penetration test or an audit of ignored files on the computer.

Performance uses 5,000 generated JSONL events (250 transactions x 20; 1,883,748 bytes including contract), three fresh cases in one warmed process, and an actual selected-transaction analysis. All final totals are below 10 seconds; the exact latest measured values, CPU observations, database size and host are in the [release report](docs/T07_RELEASE_READINESS.md) and manifest. No cached analysis or uncontrolled load test. Peak RAM was not measured.

Failed attempts are preserved: wrong relative Windows interpreter invalidated the initial clean-install attempt (parent editable environment restored, fresh absolute interpreter used); the array workload exceeded the existing document-node limit and was replaced by supported JSONL without weakening limits; original import/analysis totals of 77.557/87.703/87.718s failed; intermediate 200-event click-to-render of 2.453s failed despite a fast renderer; profiling identified repeated contract preparation, and the stronger complete-time browser gate now passes. A new test-file BOM failed TypeScript before UTF-8 normalization and successful reruns. None is counted as acceptance.

AI assistance and installed verification/review guidance were used, with an independent read-only review of security fixes and scoped preparation. The November 16 private prototype and prior design knowledge remain disclosed; no private code/history/environment, original repository or backups were accessed or imported. LATE_CAPTURE remains unchanged. Changed implementation areas are OpenAPI/redaction, route matching/correlation, shared analysis and MCP error handling; tests, performance utilities, release/reproduction documents and this record accompany them. All staged files, local Markdown links and secret/path hits were reviewed before the normal local commit.

Known limits: local single operator, Windows/Python 3.12/Chromium, documented body/mapping support, no universal secret detection, unsigned sandbox verification, dense 200-node fit-all view requiring zoom or event list. Third-party desktop MCP clients, manual screen-reader review, other OS/browsers, peak memory and hosted deployment are NOT RUN. Local live demo is ready; timed human rehearsal, organizer/license/eligibility decisions and authorized packaging/publication/submission remain pending. No push, merge, deployment, publication or submission. T08/T09 were not started. Stop after T07.

## T08 - Product demonstration, recording and pitch

Phase: event. Status: completed / PASS for the canonical automated T08 gates and local presentation deliverables. Started at `2026-11-21T22:50:25.998622-06:00`, America/Costa_Rica; accepted video render finished at `2026-11-21T23:10:19.790396-06:00`. Final verification time is recorded in [T08_VERIFICATION.json](docs/evidence/T08_VERIFICATION.json). Initial clean event HEAD and recorded application revision: `ed232255f09da83f684c8803f4bb862816e4443a`, branch `codex/event-20261120`. All 86 T07 source hashes were revalidated before and after the work. Main remains `8fd506fccaa617f0dd47f9db4d455c5e695f044d`. The later local commit contains presentation/capture source and documentation, not application changes; its SHA is reported after committing.

Two actual automated Playwright/official SDK rehearsals passed from independent temporary SQLite databases and fresh sandbox executions. Accepted artifacts are `artifacts/t08/captures/final/run-1/` and `artifacts/t08/captures/guarded/run-2/`. Browser journeys took **58.944 / 58.465 seconds** (whole Playwright runs 69.795 / 68.385 seconds), one passed test per run, zero skipped/failed/flaky. Six distinct D01/D02/D06 case IDs verify reset isolation. D01 selected the missing `/currency` finding, opened exact request and contract locators, displayed deterministic Understand It and conditional Inventory `not_applicable`. Corrected D02 actually executed and produced zero findings; the separate sandbox report is `passed / integration_flow`, while imported analyses remain `not_tested / schema_only`. Missing-ID and configured ambiguous-candidate controls retain uncertainty and zero fabricated edges. Real SDK 2.3.0 discovery/calls exercised exactly three tools with REST parity and 21/28 evidence references for each D01/D02 pair. No successful API response was simulated.

Preserved **18 original 1920x1080 screenshots**, two raw browser WebM recordings, real execution/SDK/browser reports and hashes. The English product film at `artifacts/t08/video/flowtrace-demo.mp4` is **164.011 seconds, 1920x1080, 30 fps, H.264/AAC**. Final render exited 0 in 227.172 seconds; full stream decoding exited 0. Extracted final frames were visually inspected. Ten local Microsoft Zira synthetic narration segments contain 375 words; word/audio/scene timing and non-silent unclipped WAV checks pass. Burned captions and editable SRT are supplied. The film is explicitly an edited recorded demonstration using actual screenshots and labeled report excerpts, not a claimed live execution or human narration. No external audio service or production API was used.

The eight-slide English pitch at `artifacts/t08/deck/v5/FlowTrace-T08-Pitch.pptx` has editable text and notes, with a PDF fallback and eight native slide previews. PowerPoint 16.0 reopened the sanitized package; all eight slides were inspected. Checks found 37 editable text runs, eight note parts, four original byte-identical screenshots, zero text overflow, no external relationships/private paths and generic project metadata. Complete storyboard, narration, scene/capture/subtitle plan, five-minute presenter script, reset steps, offline fallback and limitations are linked from [T08_DEMO_READINESS.md](docs/T08_DEMO_READINESS.md).

Actual supplementary checks: `npm.cmd --prefix web run typecheck`, Python compilation of both capture helpers, ordinary Playwright discovery (the original 22 tests only), isolated video TypeScript check/production bundle and dependency audit all exited 0. The video project pins Remotion 4.0.545 and React 19.3.1 separately; its final audit reports zero vulnerabilities. Application code and locks did not change; the full T07 regression suite was not rerun or misrepresented as a new T08 result. Source/artifact hashes, local Markdown targets and staged privacy/diff checks support the final record.

Failed attempts remain documented and excluded from acceptance: capture-helper selectors and collapsed controls, one interrupted pre-guard recording, PowerPoint metadata/XML/text-format automation, SAPI default-format caption timing, an audio frame-preview EINVAL, and early video renders stopped for label encoding/caption layout. Unused scaffold lint dependencies with nine moderate advisories were removed before the final clean isolated audit. These corrections affected only presentation/capture tooling. No application redesign or feature was needed.

AI assistance and installed browser, presentation, Remotion/HyperFrames inspection and verification guidance were used, with independent review of source integrity, captions, deck packaging and capture evidence. The November 16 planning/private prototype and prior design knowledge remain disclosed. Its code/history/environment and original repository/backups were not accessed or imported. The LATE_CAPTURE event baseline remains unchanged. Only reviewed documentation and non-sensitive presentation/capture source enter the local commit; audio, screenshots, databases, videos and binary decks remain ignored local artifacts.

Limits: human spoken five-minute rehearsal and full human listening are **NOT RUN**. Windows/Chromium, local synthetic narration and the official Python SDK are verified; other operating systems, desktop MCP clients and slide-app imports are not. All data and correction claims are synthetic and sandbox-scoped. T09 can use these materials after separate authorization, but organizer delivery/eligibility/license requirements and any publication remain pending. No push, merge, deployment, publication, Marketplace action or submission. Stop after T08; T09 has not started.

## T09 - Final packaging and submission readiness

Phase: event. Status: in_progress / **PARTIAL for overall submission readiness; local technical preparation PASS**. Initial state inspected at `2026-11-21T23:29:14-06:00`, America/Costa_Rica, with clean expected HEAD `cb9c28a64824b330e2a2e1abd60f39e67145221e` on `codex/event-20261120`. T09 adds documentation, third-party notices, portable evidence and a local packaging helper; application code/runtime locks remain byte-identical to the tested T07 release `ed232255f09da83f684c8803f4bb862816e4443a`. Main stays `8fd506fccaa617f0dd47f9db4d455c5e695f044d`. The local commit containing this record identifies the final source; post-commit package identity and smoke results are recorded in ignored delivery sidecars, not fabricated as a self-referential SHA.

Fresh package installation actually ran from a Git archive of the accepted T08 commit in `artifacts/t09/reproduction/clean/`, with no inherited Git/environment/dependency tree. All 48 hash-required Python wheels downloaded from the explicit PyPI index, a new venv installed a non-editable project wheel, and all 28 installed application source files matched. Fresh npm ci installed 95 packages. All 169 archived files remained unchanged; all 86 T07 hashes passed before/after. Installation/checks ran from `23:31:09.701545-06:00` to `23:35:52.324413-06:00`; all 16 commands exited 0 with no workaround or source repair.

Actual results: **299 backend tests passed in 55.21s**, **8 frontend units passed**, schema agreement/TypeScript/production build/pip check passed; **22 real Chromium regressions passed in 51.783s** and **2 freshly executed D01/D02 browser tests passed in 10.056s**. Zero failures/errors/skips/flaky results. Official MCP SDK 2.3.0 discovered/called all three tools with REST parity and 21/28 evidence references. Standalone D01/D02 execution/import assertions passed, retaining expected D01 failure and sandbox-only D02 verification. Five new actual screenshots and execution results were retained. T07 performance was not rerun; OS/browser prerequisites and caches were pre-existing, while project environments were new.

Connected GitHub read-only checks and actual `git ls-remote --heads --tags` confirmed the existing public repository still has only main at the planning baseline; no local remote is configured. Initial reachable-history audit covered 11 commits, 242 distinct blobs and 169 source files. Four scanner hits were synthetic PEM markers and a fictional rejection-test path; no production credential or personal operator path was found. All authors use the public noreply identity. The independent object database has no alternates or known private commits. Final package/source inventories recalculate T09 additions, including the packaging helper's explicitly fictional path allowlist; no history is rewritten.

All 81 T08 retained artifact hashes and 86 tested source hashes were rechecked. MP4 remains 22,014,592 bytes/164.011s/1080p; PPTX 623,872 bytes/eight slides; PDF 499,738 bytes/eight pages. OOXML CRC, PDF structure, MP4 signature and all 18 original PNG dimensions/hashes pass, preserving prior native-render/full-decode evidence for identical bytes. The packaging preflight from T08 produced 245 files with byte/hash/CRC verification. Final output is `artifacts/t09/flowtrace-t09-review.zip` plus the expanded review directory and inventory sidecars. Only allowlisted synthetic evidence/media are bundled; no raw installation logs, databases, credentials, environments, dependency/browser/codec/font binaries or private backup is included.

License audit covers 48 Python distributions, 152 frontend lock locations and 298 video lock locations. It preserves factual notices and the exact upstream Remotion license for the copied captions component, without selecting a FlowTrace public license. Public clearance remains PARTIAL pending owner project-license choice, Remotion entity eligibility, Windows/Office entitlement, desktop Zira narration clearance/replacement and Marketplace requirements. Dependency metadata alone is not redistribution clearance. The current narrated MP4 remains local pending that decision.

Official Dojo event HTML/JSON-LD corroborates the deadline `2026-11-22T23:59-06:00` and automatic Marketplace publication. Public form source supplied actual built-in labels, conditional validation and a 500-character description limit; the prepared English description is 452 characters. The authenticated active form/custom questions, registration/team/captain and track remain unverified after browser/native access failed safely. Public registration cutoff is already past. No further UI actions, form saves or submissions were attempted. Dedicated logo/banner assets are explicitly missing if those fields are enabled. Hosted video/deck/implementation URLs have not been created.

The current README now describes the working local product and tested setup rather than presenting this event checkout as documentation-only. [T09 reproduction/troubleshooting](docs/T09_REPRODUCTION.md), [publication/deployment plan](docs/T09_PUBLICATION_PLAN.md), [submission values](docs/T09_SUBMISSION_DRAFT.md), [license review](docs/T09_LICENSE_REVIEW.md), [readiness checklist](docs/T09_SUBMISSION_READINESS.md) and [portable verification](docs/evidence/T09_VERIFICATION.json) provide the handoff. Independent review checked package paths, source exclusions and claims; it corrected ambiguous logo/banner wording and selected the tested Python launcher. Staged diff/local links/private-path/secret checks precede the local commit.

AI assistance and installed planning/verification/review guidance were used for the audit, reproduction and documentation. Exact requested model names are not treated as verified per-run telemetry. The private November 16 prototype and prior design experience remain disclosed and untouched; no private source/history/environment or backup was accessed/imported. LATE_CAPTURE remains unchanged. No application/P1/P2 feature, new infrastructure or public deployment was introduced.

Remaining: owner confirms registration and active form, resolves licenses/media rights, reviews missing assets/URLs and approves exact GitHub refs, hosting and final submission separately. Safest feasible public demo is a cleared recording plus reproducible local source; direct Internet exposure of the single-operator loopback service is not recommended. Human spoken rehearsal/listen-through and other OS/browser/desktop-MCP clients remain NOT RUN. No push, merge, upload, deployment, Marketplace publication or submission. T09 stops with a reviewable local package and unresolved external decisions, not a submission receipt.
