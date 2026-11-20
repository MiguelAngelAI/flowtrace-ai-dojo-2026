# Day 1 competitive baseline and engineering readiness

Task: DAY1-STARTUP. Phase: event. Status: completed for workspace preparation only; T01 remains not started on this branch.

## Actual capture and timing

- Capture classification: **LATE_CAPTURE**.
- Actual snapshot start: **2026-11-20T17:44:20.159143-06:00**, America/Costa_Rica (UTC-06:00).
- UTC: **2026-11-20T23:44:20.159143+00:00**.
- Snapshot collection completed: `2026-11-20T23:44:23.416860+00:00` UTC.
- User-confirmed event window: November 20, 2026 at 09:00 through November 22 at 23:59, America/Costa_Rica.
- This records the observed late-start state. It does not establish what existed exactly at 09:00 and is not backdated.

Clock source: Windows system UTC, explicitly converted to UTC-06:00. `w32tm /query /status` returned exit 0 but reported not synchronized, Local CMOS Clock, and no successful sync. Three authenticated-TLS GitHub API response Date headers corroborated the system clock within 0.76 seconds at observation. This is corroboration, not certified NTP synchronization. The clock was not changed.

## Verified repository boundary

Public source: [MiguelAngelAI/flowtrace-ai-dojo-2026](https://github.com/MiguelAngelAI/flowtrace-ai-dojo-2026).

- Starting local and remote main: `8fd506fccaa617f0dd47f9db4d455c5e695f044d`.
- Tree: `039fb8553112487d7478e4860bfbdf9bf8e7ddc1`.
- Baseline graph: one parentless commit; 27 objects; only `main`, no tags.
- Independent repository with its own `.git`, no shared object storage, alternates, grafts or original private commits.
- At capture: `main` checked out; 23 tracked files, zero staged changes, zero unstaged changes, zero untracked files. No configured remotes. The published URL was queried explicitly without adding a remote or fetching history.
- GitHub: public, default branch main; remote heads/tags and all file paths, modes and blob hashes match the local baseline.
- Original main and the private T01 working repository were inspected read-only; they are separate from this competitive repository.

Existing functionality: 22 Markdown planning/procedure/prompt documents and `.gitignore`. No executable application, dependency project, lockfiles, fixtures or automated test suite exists in this baseline. Backend, deterministic engine implementation, persistence, REST/MCP product tools, UI and runnable demo are all missing. Documentation examples and future prompts are not working features.

## Pre-event disclosure

AI-assisted T00/T00.5 planning and the publication baseline predate the event. A separate T01 prototype was developed on November 16, including pending corrections. Prior prototype/design knowledge is disclosed; it is not credited as event implementation.

- Original T01 implementation: `32db00a635e3deaee6162cbad020ce62f0a0cafd`.
- Original private working HEAD: `2c9ae0f4bd05e54c2b42319c95cfa19dea4eb7c6`, branch `codex/t01-working-pre-event`.
- Preserved backup: `4d153836b1d6037c7d24a5bcc2f2d0877c02dec7`, branch `codex/backup-t01-pre-event-20261116`.
- Original main: `b42a3117ccc4071e61730b585f1beb8c0617f9b6`.
- Original working state at capture: six modified tracked files, six untracked files, no staged changes. Original T00 worktree clean.

Those SHAs are provenance references only. No private implementation, commits, corrections, environment, test results or backup artifacts were imported. Historical private test counts are not accepted event results. Original working files, index, configuration, branches, worktrees and backup artifacts remain protected by the local preservation snapshot.

## Event worktree initial snapshot

- Branch: `codex/event-20261120`.
- Worktree, relative to the independent clean repository: `artifacts/event-20261120`.
- Initial state captured: `2026-11-20T17:44:42.980947-06:00`.
- Initial HEAD: `8fd506fccaa617f0dd47f9db4d455c5e695f044d`, identical to boundary main.
- Initial files: the same 23 files, byte-identical by SHA-256; clean with no staged/unstaged/untracked changes.
- The event worktree shares only the clean repository's Git directory. Its branch/path were absent before creation. No existing branch/worktree was overwritten or removed.
- Main remains at the starting SHA. This task adds only this report and context/progress documentation on the event branch, using a normal local documentation commit after verification. No product feature is implemented.

## Environment and T01 readiness

| Tool | Observed version | Check |
|---|---|---|
| Python | 3.12.6 | `python --version`, exit 0 |
| pip | 25.1.1 | `python -m pip --version`, exit 0 |
| Node.js | 22.20.0 | `node --version`, exit 0 |
| npm | 10.9.3 | `npm.cmd --version`, exit 0 |
| Git | 2.51.0.windows.2 | `git --version`, exit 0 |
| Corepack | 0.34.0 | `corepack.cmd --version`, exit 0 |
| uv / pnpm | Not installed on PATH | Optional; neither is required by the published T01 contract |

Python 3.12 and Node 22 match the architecture defaults. pip and npm are available; no packages were installed or upgraded. Exact dependency versions, reproducible locks and compatibility remain T01 work. Availability of a package manager does not establish package compatibility.

The [canonical T01 prompt](prompts/T01_FOUNDATION.md), [roadmap T01](ROADMAP.md#t01--first-deterministic-investigation-slice-and-baseline) and [task queue](CODEX_TASK_QUEUE.md) define clear dependencies, scope and acceptance:

- Prerequisites: published specifications, actual baseline and separate event worktree are present. Explicit implementation authorization is still required.
- Scope: backend packaging, minimal Pydantic models, pure deterministic `analyze_operation`, synthetic contract/payload controls, dependency locks and a real official MCP SDK smoke test.
- Acceptance: missing currency gives a validator finding with instance/schema evidence pointers; valid input gives no violation; uncaptured body gives insufficient evidence; external references are rejected; unsupported assertions cannot yield a pass; no fixture-ID hardcoding.
- Tests required during T01: real Pytest invalid/valid/unknown/model/schema/reference tests plus actual SDK client/server smoke. No T02 persistence, full product REST/MCP tools or UI scope.
- Open implementation decisions: select exact compatible stable validator/SDK/frontend versions using their current primary documentation and actual compatibility checks, then lock them. The prepared architecture's SDK-major description is historical guidance, not a verified current version claim.

Application tests, SDK smoke, release suite and demo: **NOT RUN** because this task has no implementation and does not authorize T01. No pre-event virtual environment or private lockfile was reused.

## Checks, limitations and next action

Executed repository checks: `git status --porcelain=v1 --untracked-files=all`, `git diff --cached --name-status`, `git diff --name-status`, `git ls-files`, `git for-each-ref`, `git worktree list --porcelain`, `git rev-list --all --parents`, `git ls-tree`, `git cat-file`, `git fsck --full --strict`, `git ls-remote --heads --tags`, and anonymous GitHub metadata/commit/tree comparison. Baseline integrity checks passed; credential/personal-path signature scan found no matches in baseline blob/commit objects. The scanner is bounded, not a guarantee against every possible secret encoding.

The separate local verification record checks document links, exact scoped edits, source preservation and final branch state. Initial document reading hit a Windows console encoding error; rerunning with explicit UTF-8 succeeded without source changes. The first pre-commit whitespace check rejected Windows CRLF introduced while writing the three new/edited documents; their original LF convention was restored before revalidation. No baseline or private files were changed.

No technical blocker to assigning T01 was found. Remaining limits: late capture, unverified W32Time synchronization, exact dependency compatibility pending T01, and organizer eligibility/submission/licensing rules not independently confirmed. The user supplied the official event window; startup does not establish eligibility. The planned Friday morning foundation slot has already elapsed; no task is marked complete to compensate for the late start.

Exact next instruction: **In the event worktree, execute only `docs/prompts/T01_FOUNDATION.md` from the published specifications. Read its required source documents, recheck the branch/baseline, disclose prior design/prototype work, and do not copy private T01. Run its actual tests and SDK smoke, update progress, and commit only reviewed task files locally after validation. Stop before T02; do not push, deploy, merge or publish.** This text is a handoff, not execution authorization within DAY1-STARTUP.

## Evidence digests

Private local evidence lives under the clean repository's ignored `artifacts/hackathon/baseline/20261120T174420-159143-0600/`. These filenames identify local evidence, not public links. Raw records include machine paths and must not be published without sanitization. This report is the sanitized tracked summary.

| Local evidence file | SHA-256 |
|---|---|
| `baseline.json` | `69b3bf4de528cc541ec800b2f1af8a03fa03064e3e48ab7a902a91a98bae327f` |
| `original-preservation.json` | `f646718aed6cb9e9c7fb50b249ede05a8b7c4ea1fb929eb79ed7015d08c618e2` |
| `commands.json` | `590697d905ebe47f7ae01d2ed86eed57c2318ca7ecb1e8fa9ba100cc87570f86` |
| `event-initial.json` | `14e16963014b21dc8992318b98ec1f1d8fd24b77eb89823432c4262b5a466342` |

The following manifest describes the 23 files at the captured starting commit, before this event documentation update:

| Baseline file | SHA-256 |
|---|---|
| `.gitignore` | `122bf27f48a6c6a378ba626aaa633d319cff73d2ad6ce414f317b59628d1b81c` |
| `AGENTS.md` | `1808184faa1c1ca62291b8b9a42800e6b02dd662204107af3e811013e204e7b8` |
| `HACKATHON_PROGRESS.md` | `329456099b287fee7e3a1a1a4e5cb64ca9d24d604cffc11fa016ed616f219108` |
| `PUBLIC_BASELINE.md` | `d1c55662cd37a6744a74336fa2322bb7fe9c621b48698c2083d9dc2de3b8409a` |
| `README.md` | `70526bf2b54d81f1daedbedca36482c3fff25137e13fe57b9673abda68782229` |
| `docs/ARCHITECTURE.md` | `ec6dec1de72cea08958a9071e70a7175c3591470d7229e6c05634226e27a500f` |
| `docs/CODEX_TASK_QUEUE.md` | `c9a90b1712811c1d8b0b11001cabe606d21d61350fddced41aecd74d63b894c5` |
| `docs/DEMO_SCENARIOS.md` | `5381c7c0f93e2917983998e69e0d8e01de52d9fb49054534b749033338b9f730` |
| `docs/HACKATHON_BASELINE_PROCEDURE.md` | `4f64eb242ad99c0dfd4c3b707c5848ee079f1b5cc813031528f3f60e9274dbd3` |
| `docs/HACKATHON_RUNBOOK.md` | `75532e5a695452d6b71a8ce05efbd79c233fcc637a72cf06f5e48e266ac5a534` |
| `docs/INVESTIGATION_ENGINE.md` | `89faaba27157fe25207e3ac851e4fd8750ea45b2f1badf000c82fbf60b4c8941` |
| `docs/MVP_SCOPE.md` | `ef3e6d0027bf7538837355ce4a4c14a8a96c9940c90ee74057788b8dac92efd6` |
| `docs/PRD.md` | `abb58a30a63ebfd9bd62770acaf8f0fbafbfdb4838bb675021eadc7a5f4b87d2` |
| `docs/PRODUCT_POSITIONING.md` | `e18ebffa3391cf2c5c2cc90687283ae867ea06ac27cc678c2f852f27c9872148` |
| `docs/PUBLICATION_READINESS.md` | `2ba32580ebb11cb96b1c730bb183b245bc9905f004a4c2ae69dd3ad046d6f3c5` |
| `docs/ROADMAP.md` | `c2184740fdfb7944992042d6af6c830033775e6a10f39a0bdfc8fb7aa28b6ffe` |
| `docs/SUBMISSION_REQUIREMENTS.md` | `67ed5037381dde37834f93f639487305c396c1fb59e277313ad62475c96cc147` |
| `docs/T00_5_RELEASE_AUDIT.md` | `8d8eede96283923f655be309a7f24b8b933e3152f1613bde9f2f0aaddb14b27b` |
| `docs/prompts/T01_FOUNDATION.md` | `7f8bcb32a67516bb9d09689b630ee9680a180514cba9a2d303cde9978aba3944` |
| `docs/prompts/T02_FOUNDATION.md` | `ce6ef96dacfdc1926bffcd8760279b8f73c171322af490e39dab43a5d3553fb4` |
| `docs/prompts/T03_CORRELATION.md` | `5b14ed745aa5695c1d4a0b921be83e96b9bc28bf8063347708b66e8f6852ee94` |
| `docs/prompts/T04_MCP_API.md` | `d619f8a5a83296bb25aec6b7fb49f0de06885f48880e4115f21028b18b2a10d5` |
| `docs/prompts/T05_VISUAL_WORKSPACE.md` | `d5de30ef2aab36b13cfa4f145a6c9b4df1927f9db679a2f321156403badb548e` |
