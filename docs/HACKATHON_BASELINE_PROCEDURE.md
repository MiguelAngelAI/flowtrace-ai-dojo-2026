# Competitive Baseline Procedure

**T00.6 baseline-context override:** capture the actual competitive baseline of this clean repository at event start, not the original private repository. Use [PUBLIC_BASELINE.md](../PUBLIC_BASELINE.md) for the current Git/worktree sequence. Retain the record fields, truthful timing and pre-event disclosure requirements below. Original-root inventories and private backup commands below describe historical local context, not prerequisites available in a public clone. The future competitive baseline has not been captured.

Prepared 2026-11-16. **The final competitive baseline has not been captured.** Official start under the user's brief: 2026-11-20 09:00:00 America/Costa_Rica (UTC−06:00; 15:00:00Z). This document is a procedure, never a future-dated completion record.

## What the baseline means

Capture what actually exists at the boundary, including work outside main that influenced the project. A documentation-only main does not mean no implementation existed. Disclose T00/T00.5 planning, the separate November 16 T01 prototype, original commits, pending corrections and any later pre-event work. Historical test counts are reported results until rerun on the exact target revision; do not attribute them to main or the event branch.

Two snapshots are required: the boundary repository inventory before event changes, and the event worktree's initial state after creating it from the recorded main SHA. The starting SHA must match; creation of a new branch is not product progress. If main changes between captures, stop and reconcile rather than silently choosing a newer baseline.

## At the actual start

Run from the original repository root. PowerShell uses an explicit UTC offset so host timezone does not change the record:

```powershell
$capturedUtc = [DateTimeOffset]::UtcNow
$capturedCR = $capturedUtc.ToOffset([TimeSpan]::FromHours(-6))
$eventStart = [DateTimeOffset]::Parse('2026-11-20T09:00:00-06:00')
if ($capturedCR -lt $eventStart) { throw 'Too early: this can only be a pre-event snapshot.' }
$capturedCR.ToString('o')
$capturedUtc.ToString('o')
git rev-parse main
git branch --show-current
git status --porcelain=v1 --untracked-files=all
git worktree list --porcelain
git for-each-ref --format='%(refname:short) %(objectname)' refs/heads
git log --format='%H %aI %cI %s' main
git ls-tree -r --name-only main
git diff --stat
git ls-files --others --exclude-standard
```

Record the exact outputs locally, reviewing source paths and metadata before any publication. Do not print remote URLs or configuration containing embedded credentials. Capture the remote inventory with credential redaction if remotes exist. Run `git -C artifacts/t00-main status --porcelain=v1 --untracked-files=all` to capture the separate T00 worktree's state; original-root status describes T01, not main.

Do not change the computer clock to make capture appear punctual. At 09:00 record the actual time as closely as practical; record clock source/synchronization confidence. If absent at the boundary, label the later record `late_capture` and its limitations; earlier commits help reconstruct state but do not create a retrospective exact-time observation. No automation is scheduled by T00.5.

## Record fields

Save a local, ignored record under `artifacts/hackathon/baseline/<actual-timestamp>/` using a new path. Never replace an existing record. A sanitized public summary may be committed afterward, clearly distinguished from full private evidence.

| Field | Required content |
|---|---|
| Capture identity | Actual Costa Rica timestamp with offset, UTC timestamp, clock source/confidence, on-time or late |
| Repository state | Main full SHA, current original branch/HEAD, all local branches, worktree inventory, Git version |
| Working tree state | Clean/dirty and tracked/untracked counts for each relevant worktree; relevant file SHA-256 manifest; staged/unstaged distinction |
| Existing functionality | Main: documentation-only, unless changed and verified. Separate prototype: actual pre-event scope; do not imply a finished product |
| Existing tests | Test inventory/revision and actual results or `NOT RUN`; historical reported counts labeled as such |
| Limits | Unsupported features, unresolved failures, pending correction/revalidation, missing organizer rules |
| Pre-event disclosure | T00/T00.5 documentation, T01 prototype and corrections, AI-assisted work, relevant original commit IDs/dates |
| Event branch | Name, worktree relative path, starting SHA and confirmation it matches boundary main |
| Evidence integrity | Relative artifact names, file hashes, command results and record revision; do not expose private source paths or credentials |

The initial T01 prototype snapshot remains `4d153836b1d6037c7d24a5bcc2f2d0877c02dec7` at the T00.5 audit. Verify it again; do not assume it covers future edits. Do not create a public tag pointing to private T01 or push any backup reference. Preserve all original refs regardless of the event path.

## Event change tracking

After each assigned task, record task ID, current SHA, actual local times, changed files, evidence, tests with exit codes, limitations and phase. Create a normal local commit after relevant validation and review only the assigned files. Never amend/rebase old commits to change attribution. A failed task stays incomplete even if a checkpoint commit preserves it.

At the end, use the **captured** baseline and final event SHA, not assumed placeholders:

```powershell
# Set these from the recorded baseline and actual final event revision.
$baselineSha = '<recorded full baseline SHA>'
$finalSha = '<actual final event SHA>'
git merge-base --is-ancestor $baselineSha $finalSha
if ($LASTEXITCODE -ne 0) { throw 'Baseline is not an ancestor; investigate and disclose.' }
git log --reverse --format='%H %aI %cI %s' "$baselineSha..$finalSha"
git diff --stat $baselineSha $finalSha
git diff --name-status $baselineSha $finalSha
```

A commit created during the event may contain older work; timestamps alone do not determine eligibility. Disclose reuse, prior prototype knowledge and externally generated assets. Never convert a local backup into “new event work” by recommitting or copying it. The current default does not authorize such reuse.

## Reviewer-facing baseline summary template

```text
Status: not captured | captured | late_capture
Actual capture (Costa Rica / UTC):
Starting main SHA:
Event branch/worktree and initial SHA:
Clean/dirty state and file inventory:
Existing functionality on the selected branch:
Separate pre-event work and original commits:
Existing tests: actual run / historical report / not run:
Known limitations and unresolved rules:
Local evidence manifest and sanitized public references:
Final event SHA and new commit range (fill only after work):
```

Do not fill any field with a predicted future result. Public evidence must use accessible sanitized artifacts, not links into `.git/local-backups` or private machine paths.
