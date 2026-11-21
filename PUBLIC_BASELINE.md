# T00.6 — Clean Public Baseline

**T01 event update, 2026-11-20:** this event branch now includes the accepted foundation described in [T01 results](docs/T01_FOUNDATION_RECORD.md). The Day 1 and November 16 statements below are dated snapshots. Main and the private pre-event prototype remain outside this implementation change.

**Day 1 update, 2026-11-20:** the competitive baseline was captured as `LATE_CAPTURE` at 2026-11-20T17:44:20.159143-06:00. See the [actual baseline and readiness record](docs/EVENT_BASELINE_20261120.md). The November 16 preparation statements below remain historical, including the then-unpublished state; GitHub main is now verified at `8fd506fccaa617f0dd47f9db4d455c5e695f044d`. No application implementation has begun on the event branch.

Prepared 2026-11-16, America/Costa_Rica. This repository is a new, independent documentation snapshot, prepared locally for publication review. **No remote repository has been created, no push has occurred, and no implementation task has begun in T00.6.**

## Provenance and scope

The approved source is the original repository's T00.5 main at `b42a3117ccc4071e61730b585f1beb8c0617f9b6`. Its 22 tracked documentation/ignore files were exported by reading that exact commit's blobs. The original `.git`, objects, refs, index, worktrees, local backups, environment files and application code were not copied. This candidate receives one new parentless initial commit on main, with no inherited historical commits. Source SHAs in prose are attribution references, not imported Git objects.

The original repository, its main branch and all pre-event T01 work remain unchanged locally. The original T01 backup is `4d153836b1d6037c7d24a5bcc2f2d0877c02dec7`. Its implementation and pending corrections were developed before the event; they are not included here and are not claimed as event progress. A fresh public history is a privacy measure, not a claim that the project or its design began today. Original development dates and historical test claims remain disclosed in [HACKATHON_PROGRESS.md](HACKATHON_PROGRESS.md).

The original history contains a personal path in two historical progress-file blobs. Those blobs and all original commits stay in the original repository; they are absent from this candidate. No original history was rewritten. No license is selected or added. Public visibility does not grant an open-source license.

## How to read the preserved records

Earlier T00/T00.5 audits and procedures describe the **original repository at the time of those tasks**. Their references to main's old ancestry, the original T00 worktree, private backup paths, local audit artifacts and historical publication blocker are historical evidence. They do not describe this new repository's object database. Those local paths are prose references, not clickable public evidence links or bundled files.

For this candidate, this document supersedes the original-repository branch/publication commands in [PUBLICATION_READINESS.md](docs/PUBLICATION_READINESS.md), [HACKATHON_RUNBOOK.md](docs/HACKATHON_RUNBOOK.md) and [HACKATHON_BASELINE_PROCEDURE.md](docs/HACKATHON_BASELINE_PROCEDURE.md). Do not run their old publication commands against the original repository. Product scope, task IDs, tests and security rules remain unchanged.

The following candidate-only adjustments provide that context: README, AGENTS, HACKATHON_PROGRESS, PUBLICATION_READINESS, HACKATHON_RUNBOOK and HACKATHON_BASELINE_PROCEDURE each receive a short notice linking here. Sixteen source files remain byte-for-byte identical to the approved Git blobs. This new document is the only added file. No product specification, application code or test result is introduced.

## Exact publication inventory

There are 23 intended tracked files: 22 Markdown documents and `.gitignore`.

```text
.gitignore
AGENTS.md
HACKATHON_PROGRESS.md
PUBLIC_BASELINE.md
README.md
docs/ARCHITECTURE.md
docs/CODEX_TASK_QUEUE.md
docs/DEMO_SCENARIOS.md
docs/HACKATHON_BASELINE_PROCEDURE.md
docs/HACKATHON_RUNBOOK.md
docs/INVESTIGATION_ENGINE.md
docs/MVP_SCOPE.md
docs/PRD.md
docs/PRODUCT_POSITIONING.md
docs/PUBLICATION_READINESS.md
docs/ROADMAP.md
docs/SUBMISSION_REQUIREMENTS.md
docs/T00_5_RELEASE_AUDIT.md
docs/prompts/T01_FOUNDATION.md
docs/prompts/T02_FOUNDATION.md
docs/prompts/T03_CORRELATION.md
docs/prompts/T04_MCP_API.md
docs/prompts/T05_VISUAL_WORKSPACE.md
```

No backend, frontend implementation, executable test suite, dependency lock, database, local backup artifact, binary, environment file or license file is included. Code fences are documentation examples/procedures, not implemented features. A private export/audit manifest records source and candidate file digests; it is not part of this public inventory.

## Review and identity

The preparation checks cover the complete proposed file inventory, Markdown links/JSON examples, credential/private-key patterns, credential assignments, personal absolute paths, private endpoints, binary/large blobs, commit metadata and the absence of inherited commits, shared object storage or alternate object databases. A passing bounded scanner means no matching secrets were found, not a universal guarantee against every possible encoding. Historical claims are preserved as historical; no application tests are run for this documentation task.

The new repository's author/committer identity uses the authenticated public GitHub login and its ID-based noreply address, not a personal email or the original commits' metadata. GitHub documents this format in its [email reference](https://docs.github.com/en/account-and-profile/reference/email-addresses-reference). Configuration is local to the new repository; original/global Git configuration is not changed.

## Proposed destination and authentication

- Proposed repository: `MiguelAngelAI/flowtrace-ai-dojo-2026`.
- Proposed public URL, not yet created: `https://github.com/MiguelAngelAI/flowtrace-ai-dojo-2026`.
- Description: `Planning and hackathon execution kit for an evidence-driven API investigation platform with MCP and a standalone workspace. Temporary name.`
- Visibility/default branch: public/main, subject to explicit approval.
- No auto-generated README, gitignore or license on the remote; this reviewed commit supplies the files.

Read-only checks during T00.6 authenticated the connected GitHub account as `MiguelAngelAI`; Git Credential Manager has the same saved account. GitHub CLI was not found on PATH or standard installation paths. No token was extracted or displayed. A saved account/connector session does not prove Git push permission. An owner-scoped search returned no matching repository; an exact repository-search attempt could not establish existence/access, so confirm the exact destination before creation. No remote is configured in either repository.

Available route without installing tools: after approval, create an empty repository through the authenticated GitHub browser, then use existing Git/Git Credential Manager for an explicit single-ref push. Alternatively use GitHub CLI after separately requested installation/authentication. Do not treat an unavailable `gh` command or an API/network error as proof the destination does not exist. If the destination already exists, inspect it and obtain a separate plan; do not overwrite it.

## Publication procedure — requires explicit approval

Approval must identify this candidate's exact full initial commit SHA (from the release report), the owner/name, public visibility, and the reviewed 23-file content. Publishing this candidate no longer requires approval to expose the original historical personal path: that path is excluded. Approval to prepare this local repository is not approval to publish it.

Run the following only **inside the clean candidate repository**, after approval. Never use the original workspace or its T00 worktree as the push source. `$approvedSha` must come from the reviewed release report, not simply from whatever HEAD happens to be later.

```powershell
$approvedSha = '<full clean initial commit SHA explicitly approved by the user>'
$repo = 'MiguelAngelAI/flowtrace-ai-dojo-2026'
$url = 'https://github.com/MiguelAngelAI/flowtrace-ai-dojo-2026.git'
if ((git branch --show-current) -ne 'main') { throw 'Wrong publication branch.' }
if ((git rev-parse HEAD) -ne $approvedSha) { throw 'HEAD differs from approval.' }
if ((git rev-list --count --all) -ne '1') { throw 'Expected one clean commit.' }
if ((git rev-list --parents -n 1 HEAD) -ne $approvedSha) { throw 'Expected a parentless commit.' }
if (-not (Test-Path -LiteralPath '.git' -PathType Container)) { throw 'Expected an independent repository.' }
if (Test-Path -LiteralPath '.git/objects/info/alternates') { throw 'Shared object storage is forbidden.' }
if (git status --porcelain=v1 --untracked-files=all) { throw 'Candidate is not clean.' }
if (git remote) { throw 'Unexpected configured remote; inspect first.' }
git ls-tree -r --name-only HEAD
git fsck --full --strict
if ($LASTEXITCODE -ne 0) { throw 'Repository object check failed.' }
```

Review the actual file list, scan record and Git hooks. Then, through the approved account's browser, create an **empty public** `flowtrace-ai-dojo-2026` repository with the description above, no initialization options and no license. Stop if the owner/name is unavailable or the destination already has content. This is an external action and is not performed by T00.6. If CLI is installed/authenticated later, the equivalent creation action is:

```powershell
gh auth status
if ($LASTEXITCODE -ne 0) { throw 'CLI authentication is not verified.' }
if ((gh api user --jq .login) -ne 'MiguelAngelAI') { throw 'Wrong authenticated account.' }
gh repo create $repo --public --description 'Planning and hackathon execution kit for an evidence-driven API investigation platform with MCP and a standalone workspace. Temporary name.'
if ($LASTEXITCODE -ne 0) { throw 'Creation failed; inspect before proceeding.' }
```

After observing successful creation, inspect the remote and preview only main. Authenticate through the normal credential-manager/browser flow if necessary; never put a token in a command or chat.

```powershell
$remoteRefs = git ls-remote --heads --tags $url
if ($LASTEXITCODE -ne 0) { throw 'Remote identity/access cannot be verified.' }
if ($remoteRefs) { throw 'Remote is not empty; stop without overwriting anything.' }
git -c push.followTags=false push --dry-run --no-follow-tags --recurse-submodules=no $url refs/heads/main:refs/heads/main
if ($LASTEXITCODE -ne 0) { throw 'Push preview failed.' }
# Inspect preview: exactly one new main branch and no other refs.
if ((git rev-parse main) -ne $approvedSha) { throw 'Main changed after review.' }
if (git status --porcelain=v1 --untracked-files=all) { throw 'Files changed after review.' }
git -c push.followTags=false push --no-follow-tags --recurse-submodules=no $url refs/heads/main:refs/heads/main
if ($LASTEXITCODE -ne 0) { throw 'Push failed; do not force.' }
git ls-remote --heads --tags $url
git ls-remote --symref $url HEAD
```

Verify server main equals the approved SHA, no other branch/tag was published, default branch is main and an unauthenticated viewer can access the repository. Set main as default in GitHub settings if necessary. CLI alternative: `gh repo edit $repo --default-branch main`, then `gh repo view $repo --json nameWithOwner,visibility,defaultBranchRef,url`. Record actual outcomes and public URL only after verification. No force, all-branches, mirror or all-tags push is permitted. No remote configuration is needed in the original repository. Command references: [Git push](https://git-scm.com/docs/git-push), [GitHub CLI creation](https://cli.github.com/manual/gh_repo_create).

## Future event development starts from this clean history

The actual event baseline remains uncaptured. At November 20, 2026, 09:00 America/Costa_Rica, record actual Costa Rica/UTC time, this repository's then-current reviewed main SHA, branch/worktree inventory, clean/dirty state, functionality/tests and pre-event disclosure. Do not use the original private repository's main SHA as this public branch's competitive baseline. Use the record fields and honest timing rules in [HACKATHON_BASELINE_PROCEDURE.md](docs/HACKATHON_BASELINE_PROCEDURE.md), substituting this clean repository for the original-repository capture context. If late, record a late capture; never backdate.

After a separate instruction to begin engineering, create a new event worktree **owned by this clean repository**. From the clean repository root, after recording the baseline:

```powershell
$eventBranch = 'codex/event-20261120'
$eventPath = 'artifacts/event-20261120'
$recordedBaseline = '<actual full clean-main SHA recorded at event start>'
if ((git rev-parse main) -ne $recordedBaseline) { throw 'Main differs from the recorded baseline.' }
if (git status --porcelain=v1 --untracked-files=all) { throw 'Review pending baseline changes first.' }
git show-ref --verify --quiet "refs/heads/$eventBranch"
if ($LASTEXITCODE -eq 0) { throw 'Event branch exists; preserve and inspect it.' }
if ($LASTEXITCODE -ne 1) { throw 'Cannot verify branch absence.' }
if (Test-Path -LiteralPath $eventPath) { throw 'Event path exists; do not replace it.' }
git worktree add -b $eventBranch $eventPath $recordedBaseline
if ($LASTEXITCODE -ne 0) { throw 'Worktree creation failed.' }
git -C $eventPath rev-parse HEAD
git -C $eventPath status --short --branch
```

Execute only the assigned task. T01 must exist and pass its tests on the clean event branch before T02; the private pre-event prototype is not a dependency available here. Do not fetch, merge, cherry-pick or copy private T01 code or attach the original repository as a remote. Disclose prior design/prototype work even when implementing from the public specification. Retain the original repository and backups unchanged as private records. Make scoped local commits with actual test evidence; do not push event code or merge it to public main without the relevant authorization.

For final attribution, compare the captured clean-main baseline SHA with the actual final event revision. Earlier source SHA references document provenance only; no graph relationship to the original repository is claimed or needed. Remaining external decisions are publication approval, verified write access/destination availability, licensing if required, organizer requirements and registration. Do not begin T01/T02 or record a future event baseline during T00.6.
