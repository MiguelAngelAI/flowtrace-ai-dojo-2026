# Hackathon Execution Runbook

**T00.6 execution-context override:** this candidate has an independent clean history. Use the baseline/worktree/publication commands in [PUBLIC_BASELINE.md](../PUBLIC_BASELINE.md), run from this clean repository. Original-root worktree/recovery commands below are historical reference and must not be executed here or used to import private T01. Task order, acceptance gates and checkpoints remain unchanged; no event work has started.

Prepared 2026-11-16. This is a future procedure, not an executed event baseline. Read [AGENTS.md](../AGENTS.md), [ROADMAP.md](ROADMAP.md), [MVP_SCOPE.md](MVP_SCOPE.md) and [SUBMISSION_REQUIREMENTS.md](SUBMISSION_REQUIREMENTS.md). Task IDs, gates and estimates remain owned by the roadmap.

## Branch and dependency decision

Main contains T00 planning and T00.5 preparation only. The preserved pre-event T01 branch is real prior work, but its tests do not satisfy a dependency on a documentation-only branch. The default execution path is a new event worktree based on reviewed main, then T01 from the published specification, then T02. Do not merge, cherry-pick or copy private T01 code, including its pending corrections, into main or the event branch under this authorization. Keep prior prototype/design experience disclosed even if the foundation is rebuilt. Organizer eligibility is unresolved until confirmed; separate branches do not prove eligibility.

The T00.5 task does not authorize executing any engineering prompt. If the user later elects reuse of private code, stop and obtain a separately scoped instruction defining the destination, disclosure, baseline and publication boundary. Do not infer that exception from the existence of a backup.

## November 20 startup — at 09:00 Costa Rica

- [ ] Confirm the clock/timezone and organizer rules. Record the boundary at the actual start, before changing source. If missed, record a late capture with the true time; never backdate.
- [ ] Capture main's SHA, branch inventory, worktrees, clean/dirty state and pre-event disclosure using [HACKATHON_BASELINE_PROCEDURE.md](HACKATHON_BASELINE_PROCEDURE.md).
- [ ] Verify the original working branch and backup still exist; no operation may overwrite their dirty files or original index.
- [ ] Create the event worktree only after the boundary record and a future instruction to begin work. Confirm destination/branch do not already exist; otherwise inspect and stop instead of replacing them.
- [ ] Record the event worktree's initial SHA and functionality: no application on main, private pre-event prototype disclosed separately.
- [ ] Check prerequisites and execute T01 only when explicitly requested. After local validation and commit, T02 becomes eligible on that revision.

Future PowerShell commands, run from the **original repository root**. These commands are not executed by T00.5:

```powershell
$eventBranch = 'codex/event-20261120'
$eventPath = 'artifacts/event-20261120'
git worktree list --porcelain
git status --short --branch
git rev-parse main
git show-ref --verify --quiet "refs/heads/$eventBranch"
if ($LASTEXITCODE -eq 0) { throw 'Event branch already exists; inspect without replacing it.' }
if ($LASTEXITCODE -ne 1) { throw 'Cannot verify event branch absence.' }
if (Test-Path -LiteralPath $eventPath) { throw 'Event path already exists; preserve and inspect it.' }
git worktree add -b $eventBranch $eventPath main
if ($LASTEXITCODE -ne 0) { throw 'Worktree creation failed; inspect before proceeding.' }
git -C $eventPath status --short --branch
git -C $eventPath rev-parse HEAD
```

The original root retains its T01 branch and dirty files. The existing `artifacts/t00-main/` worktree remains the documentation/publication source. A future event implementation branch is not automatically authorized for push, merge or deployment.

## Dependency-ordered execution checklist

- [ ] T01: establish and test the deterministic foundation on the selected event branch. Use [T01_FOUNDATION.md](prompts/T01_FOUNDATION.md).
- [ ] T02: persist bounded evidence imports, contract selections and provenance. Use [T02_FOUNDATION.md](prompts/T02_FOUNDATION.md); the filename is a handoff label, not a renumbering of T01.
- [ ] T03: correlate transactions, preserve unknowns and project the graph. Use [T03_CORRELATION.md](prompts/T03_CORRELATION.md).
- [ ] T04: expose one analysis through REST and three MCP tools. Use [T04_MCP_API.md](prompts/T04_MCP_API.md).
- [ ] T05: build the standalone visual investigation. Use [T05_VISUAL_WORKSPACE.md](prompts/T05_VISUAL_WORKSPACE.md).
- [ ] T06: execute the three-service failing/corrected demo with real run evidence.
- [ ] T07: pass release, security, schema, MCP, UI and reproducibility gates.
- [ ] At most one eligible optional T11/T12/T13 improvement; T10 needs separately available time. Otherwise repair P0.
- [ ] T08: rehearse and capture a truthful demonstration.
- [ ] T09: assemble the package, disclosure and submission fields. Publication/submission is a separate approval boundary.

See [CODEX_TASK_QUEUE.md](CODEX_TASK_QUEUE.md) for acceptance/tests/stop conditions. Checkboxes remain unchecked until actual evidence exists in the event record. Never treat a local commit alone as proof of a passing task.

## Checkpoints and freeze

**Friday, November 20, 20:00:** T01–T03 gates should pass on the event branch. Verify restart/provenance, missing/valid/unavailable controls, ambiguous IDs and no fabricated graph edges. Record exact commit and failed/not-run checks. If behind, cut all P1 commitments; retain the optional Sunday slot for repairs. Do not recover time by copying private T01 under the current restriction.

**Saturday, November 21, 20:00:** T04–T06 should pass: real stdio client, REST parity, browser import-to-evidence journey, failing/corrected local service execution. Freeze product scope at three services and the mandatory UI. No fourth service, XML or integrated executor. If G5/G6 fail, Sunday is repairs only.

**Sunday, November 22, 12:00:** T07 should establish a release candidate. Use the clarified workload in DEMO_SCENARIOS: import 5,000 events and analyze one selected transaction; separately render a 200-event graph. Do not report a measurement without running it.

**Sunday, 17:00 feature freeze:** only release-blocking fixes with focused regression checks. Scope may freeze earlier when P0 is threatened. Rehearsal occupies 15:00–17:00; packaging 18:00–20:00; the 20:00–23:59 buffer is for authorized submission and receipt checks, not new features. Exact deadline remains subject to organizer confirmation.

## Demo rehearsal checklist

- [ ] Fresh local case with deliberately synthetic inputs and immutable source locators.
- [ ] Imported Payments operation and required-field constraint visible.
- [ ] Actual graph and finding open the corresponding request and contract evidence.
- [ ] Unknown/ambiguous control produces uncertainty rather than an invented causal path.
- [ ] Actual MCP invocation returns matching case/revision/finding IDs; unavailable desktop-client compatibility is disclosed.
- [ ] Controlled corrected run actually executes; separate harness assertions/report support local integration verification. Uploading a claimed pass cannot create a verified badge.
- [ ] Both rehearsals fit five minutes; capture revision, commands, reset procedure and artifacts.
- [ ] Recording fallback is explicitly labeled recorded, with a reproducible tested revision. No real secrets, customer data or private filesystem paths appear on screen.

## Submission checklist

- [ ] Resolve [SUBMISSION_REQUIREMENTS.md](SUBMISSION_REQUIREMENTS.md), including repository, demo, licensing, members and AI-tool disclosure.
- [ ] Review the exact public tree **and its reachable history**. A clean latest file does not remove old sensitive blobs.
- [ ] Publish only after explicit destination/content approval; no T01 branches, tags, bundles or backup uploads.
- [ ] Distinguish planning, pre-event prototype, event work, unimplemented features and failed checks.
- [ ] Supply actual repository/demo links only when they exist and access has been checked.
- [ ] Obtain explicit submission authorization; the public Dojo description indicates submission may publish the project automatically.
- [ ] Record actual receipt and timestamp. Prepared content is not a submitted project.

## Non-destructive recovery

Never use `reset --hard`, `clean`, forced checkout, rebase, history filtering, worktree removal/prune, branch deletion, or force-push as recovery here. Preserve failed work and record the failure.

For read-only diagnosis, from the original root:

```powershell
git status --short --branch
git worktree list --porcelain
git log --all --oneline --decorate -15
git show --stat codex/backup-t01-pre-event-20261116
git bundle verify .git/local-backups/t01-20261116-014710/t01-private-local.bundle
```

The bundle path belongs to the original local workspace; public clones will not contain it. Verification reads it and does not restore over files. If an event task fails, keep its worktree intact, capture status/diff in ignored local artifacts, and create a **new** recovery branch/worktree from a verified event commit after checking name/path absence. Do not switch a dirty worktree or stash/delete work automatically. A fresh worktree created from the private T01 backup would expose pre-event code locally; do not do that for public event work under current restrictions. Recovery of private work requires a separately selected local recovery task and must never overwrite the original.

If P0 cannot be completed, prepare an honestly labeled partial prototype where organizer rules permit. No canned success outputs, reduced truthfulness, or unapproved deployment is an acceptable fallback.
