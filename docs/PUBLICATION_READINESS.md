# Publication Readiness and Safe Procedure

**Historical T00.5 procedure — superseded for this candidate.** T00.6 authorized a separate clean local snapshot; original-history publication is not the selected route. The old main/worktree commands and historical-path blocker below concern the original repository only. For this candidate use [PUBLIC_BASELINE.md](../PUBLIC_BASELINE.md), including its approval gate and explicit single-ref push. No remote creation or push has been performed.

Prepared 2026-11-16. **No repository creation, remote configuration, push, deployment or submission is authorized or executed by T00.5.** The procedures below are for a later, explicit approval of a concrete destination and reviewed content.

## Proposed identity

- Repository name: `flowtrace-ai-dojo-2026` (proposed; final brand remains undecided).
- Owner candidate: the authenticated connected account, `MiguelAngelAI`; owner/destination approval remains pending.
- Description: `Planning and hackathon execution kit for an evidence-driven API investigation platform with MCP and a standalone workspace. Temporary name.`
- Visibility/default branch: public / main, only after approval.
- License: none selected; do not request a license template or describe public visibility as an open-source license.

## Verified readiness and limits

At the initial audit, main was `c84c3b0f66718d55b388e263130108ed4d3f0d1c`, with parent `e69fa9990fa5c4f7832775570d2e4e4bdf6d5134`. Both trees contained Markdown and `.gitignore` only. No T01 implementation commit was reachable. Final T00.5 updates are normal documentation-only descendants, prepared on `codex/t00-5-release-readiness` and intended to fast-forward main after validation. See [T00_5_RELEASE_AUDIT.md](T00_5_RELEASE_AUDIT.md) for results and the final local revision record.

The existing `artifacts/t00-main/` worktree is a suitable **local publishing source**: its checkout is separate from the dirty T01 workspace. Its Git object database/configuration is shared, so it is not an independent privacy boundary. Explicitly publishing main sends its reachable history; it must never send all branches, tags, a mirror, a local bundle or an archive of the original root. The source path is relative to the original local workspace and will not exist in an ordinary public clone.

GitHub CLI was not found on PATH or common installation paths. No dependency or CLI was installed. Git Credential Manager is installed with a saved account, and the connected GitHub tool authenticated that same login. Saved credentials and a working connector do **not** prove Git push authorization or `gh` authentication. No credential value was requested or printed.

No Git remote was configured. Connected repository searches scoped to that account for `flowtrace` and `dojo` returned no matches. This is not an exhaustive guarantee that no related repository exists under another name/account. Recheck the exact approved destination immediately before creation; if it exists, inspect owner, visibility, default branch, heads and actual contents instead of overwriting it.

## Publication blocker: historical personal path

The original two main commits each contain a version of `HACKATHON_PROGRESS.md` with a personal absolute filesystem path at line 9. The value is intentionally omitted here. T00.5 removes it from the current file, but **the historical blobs remain reachable**. Ordinary main publication would expose them and commit author/committer metadata.

No credential signatures were found by the bounded scan, but that does not authorize disclosing a personal path. Do not call the entire history sanitized. Existing commits must not be rewritten or removed under the user's instructions.

Before publication, choose one explicitly approved route:

1. The owner reviews and accepts the specific historical personal-path and Git metadata disclosure, then approves publishing the reviewed main history. This is an explicit privacy decision, not implied by permission to prepare documents.
2. Separately authorize a sanitized snapshot in a **new independent publication repository**, with a clear original-history/pre-event attribution statement. This can preserve the original repository and every commit unchanged, but changes the public history model and must be reviewed before creating it. Do not create an orphan branch, rewrite the existing repository or silently substitute this route.

The commands below apply **only to route 1 after approval**. Route 2 requires its own concrete export/file-manifest review and instructions. No command below fixes or hides the historical finding.

## Later approval checklist

- [ ] Exact owner/name/visibility and source SHA approved.
- [ ] Historical path and author/committer metadata reviewed and accepted, or separately approved independent-snapshot route chosen.
- [ ] Every reachable commit is still T00/T00.5 only; no T01 ancestry or extra refs are included.
- [ ] Current tree and history scans reviewed; no real secrets, generated artifacts or unapproved license.
- [ ] Source worktree clean and main matches the exact approved SHA.
- [ ] Exact remote identity checked; no existing content will be replaced.
- [ ] Working Git/CLI authorization verified without displaying tokens.

## Exact guarded sequence for route 1 — DO NOT RUN YET

Use PowerShell from the original repository root. Install/configure GitHub CLI only in a separately authorized setup if needed; the current task did not do so. Authentication may require the user's browser/device interaction; never paste tokens into chat. Review any configured Git hooks before push.

```powershell
$publishSource = Join-Path (Get-Location) 'artifacts/t00-main'
$repo = 'MiguelAngelAI/flowtrace-ai-dojo-2026'
$url = 'https://github.com/MiguelAngelAI/flowtrace-ai-dojo-2026.git'
$approvedSha = '<exact full SHA explicitly approved for publication>'
if (-not (Get-Command gh -ErrorAction SilentlyContinue)) { throw 'GitHub CLI is unavailable.' }
gh auth status
if ($LASTEXITCODE -ne 0) { throw 'GitHub CLI authentication is not verified.' }
$actualLogin = gh api user --jq .login
if ($LASTEXITCODE -ne 0 -or $actualLogin -ne 'MiguelAngelAI') { throw 'Unexpected authenticated owner.' }
$sourceBranch = git -C $publishSource branch --show-current
$sourceSha = git -C $publishSource rev-parse HEAD
if ($sourceBranch -ne 'main' -or $sourceSha -ne $approvedSha) { throw 'Source differs from approved main.' }
if (git -C $publishSource status --porcelain=v1 --untracked-files=all) { throw 'Source is dirty; re-review it.' }
git -C $publishSource log --oneline main
git -C $publishSource ls-tree -r --name-only main
gh repo view $repo --json nameWithOwner,visibility,defaultBranchRef,url
```

**Stop after inspection.** If the destination exists, inspect it read-only and prepare a separate non-destructive plan. If inspection fails, distinguish confirmed absence from authentication/network/permission failure; do not treat any nonzero exit as proof of absence. Only after confirmed absence and the already-approved creation action:

```powershell
gh repo create $repo --public --description 'Planning and hackathon execution kit for an evidence-driven API investigation platform with MCP and a standalone workspace. Temporary name.'
if ($LASTEXITCODE -ne 0) { throw 'Repository creation failed; do not proceed to push.' }
$remoteRefs = git -C $publishSource ls-remote --heads --tags $url
if ($LASTEXITCODE -ne 0) { throw 'Cannot verify the new remote.' }
if ($remoteRefs) { throw 'Remote is not empty; inspect without replacing any refs.' }
git -C $publishSource -c push.followTags=false push --dry-run --no-follow-tags --recurse-submodules=no $url refs/heads/main:refs/heads/main
if ($LASTEXITCODE -ne 0) { throw 'Push preview failed.' }
# Inspect the preview: exactly main, normal update, no other branches/tags.
if ((git -C $publishSource rev-parse main) -ne $approvedSha) { throw 'Main changed after approval.' }
if (git -C $publishSource status --porcelain=v1 --untracked-files=all) { throw 'Source changed after review.' }
git -C $publishSource -c push.followTags=false push --no-follow-tags --recurse-submodules=no $url refs/heads/main:refs/heads/main
if ($LASTEXITCODE -ne 0) { throw 'Push failed; inspect without force.' }
gh repo edit $repo --default-branch main
gh repo view $repo --json nameWithOwner,visibility,defaultBranchRef,url
git -C $publishSource ls-remote --heads --tags $url
```

The URL is explicit, no `--all`, `--mirror`, `--tags`, force option or implicit branch selection is used. No shared `origin` configuration is required; this avoids changing the original T01 workspace's remote setup. Before the real push, recheck that main still equals `$approvedSha`; if another process changes refs, stop and re-review. Inspect server refs afterward and confirm only the approved main SHA was published. Check the resulting repository anonymously/publicly, not only in an authenticated account. Never infer visibility from a command plan.

For a browser-based alternative when CLI is absent: after the same approvals, create an empty public repository under the approved owner with no generated README, license or gitignore; then use the exact explicit-ref Git preview/push sequence and verify the default branch/visibility. Do not upload the original directory through a browser.

Command semantics were checked against [GitHub CLI repository creation](https://cli.github.com/manual/gh_repo_create) and [Git push documentation](https://git-scm.com/docs/git-push). CLI options are proposed commands, not executed results. The user has not approved either publication route.
