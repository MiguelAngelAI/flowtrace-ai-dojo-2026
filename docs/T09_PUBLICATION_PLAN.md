# T09 publication and demo-access plan

Prepared during T09; **no step below has been published, pushed, merged or
deployed**. The final approved source SHA must come from the package's
`PACKAGE.json` and completion report, never an assumed future HEAD.

## Observed GitHub and local state

The connected GitHub integration read
[MiguelAngelAI/flowtrace-ai-dojo-2026](https://github.com/MiguelAngelAI/flowtrace-ai-dojo-2026)
as public, default branch `main`, with main at
`8fd506fccaa617f0dd47f9db4d455c5e695f044d`. The initial local T09 HEAD was
`cb9c28a64824b330e2a2e1abd60f39e67145221e` on
`codex/event-20261120`. No Git remote is configured locally.

Before T09 there were 11 reachable commits, 242 distinct reachable blobs and 169
tracked files. Their only root is the public planning baseline. The independent
repository has only main and the event branch as durable local heads. Known
private pre-event commits are absent from this object database. No private
repository or backup was opened. The final package records its expanded file
inventory and exact commit separately.

The complete reachable-content scan found four reviewed matches: two synthetic
PEM-marker tests and the same fictional user-directory attack string in two
historical test blobs. These are rejection/redaction controls, not credentials
or personal operator paths. They are retained; there is no history rewrite.
No production credential, actual personal path, customer data, backup bundle or
database was found in the reviewed source. This bounded scan is not universal
secret detection.

## Publication sequence after explicit approval

1. Resolve the project license and relevant source/media clearance decisions in
   [the license review](T09_LICENSE_REVIEW.md). A license addition would be a new
   reviewed commit and requires a new package identity; do not imply the current
   unlicensed source is open source.
2. Obtain approval naming the exact final commit, repository visibility, event
   branch and baseline tag below. Revalidate clean status, branch, source inventory,
   reachable history, GitHub main and absence of conflicting destination refs.
3. Publish only the approved event branch and a baseline tag using explicit refs.
   This keeps main at the original starting point during review. No local main
   checkout or mutation is necessary.

```powershell
# PROPOSED ONLY: run after approval of the exact SHA and refs.
$candidate = '<approved T09 source_commit from PACKAGE.json>'
$baseline = '8fd506fccaa617f0dd47f9db4d455c5e695f044d'
$url = 'https://github.com/MiguelAngelAI/flowtrace-ai-dojo-2026.git'
if ((git branch --show-current) -ne 'codex/event-20261120') { throw 'Wrong branch' }
if ((git rev-parse HEAD) -ne $candidate) { throw 'Source differs from approval' }
if (git status --porcelain=v1 --untracked-files=all) { throw 'Dirty source' }
git merge-base --is-ancestor $baseline $candidate
if ($LASTEXITCODE -ne 0) { throw 'Baseline is not an ancestor' }
git ls-remote --heads --tags $url
# Inspect output: main must equal baseline; the two new refs must be absent.
# Any network/auth failure or changed destination requires renewed inspection.
git push --atomic $url ($candidate + ':refs/heads/codex/event-20261120') ($baseline + ':refs/tags/t00-public-baseline')
```

No `--all`, `--mirror`, force option, private branch, backup or unrelated tag
is included. The script is a reviewable proposal, not a resilient unattended
publisher: inspect destination state before the push. If atomic pushes are not
supported, stop and prepare a new explicit sequence rather than forcing it.

4. Verify anonymous accessibility, visibility, exact remote branch SHA, baseline
   tag target and the complete recursive file tree against the approved commit.
   Obtain the commit's tree SHA before comparing path/mode/blob tuples. The branch
   URL is then valid only after that observation; it is not a hosted link today.
5. If main must display the runnable product for judges, separately approve a
   pull request and **merge commit** into main, retaining the event branch and
   baseline tag. Do not squash, rebase, amend or rewrite event commits. GitHub
   documents that a [merge commit retains feature-branch commits](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/about-merge-methods-on-github).
   Verify the resulting main SHA/tree and baseline ancestry after merging.

The original private repository, its branches and backups stay untouched
throughout. The public baseline remains directly addressable by its original
commit even if a later approved merge advances main.

## Media hosting plan

| Asset | Proposed destination | Before approval / after authorized upload |
|---|---|---|
| Edited 164.011-second MP4 | Owner's YouTube channel, **unlisted** | Resolve narration and rendering-license clearance, review the actual file and synthetic/recorded disclosure. After upload verify playback, captions, duration, title and anonymous access. Unlisted is link-accessible, not confidential. |
| Eight-slide PPTX | Owner-controlled Google Slides import, view-only link | Review Office/font/third-party status. After import inspect all eight slides, notes, screenshot placement and sharing. Retain the original PDF if import changes layout. |
| Pitch PDF | Organizer-accepted document host | Use a view-only link and verify anonymous access; no current hosted link is claimed. |
| Source | Existing GitHub repository | Use the explicit branch/tag sequence above; preserve baseline and progress. |
| Screenshot/banner | Existing authentic capture if the enabled form allows it | Verify actual format, crop, dimensions, text readability and upload limit; never fabricate UI. |
| Logo | Pending if the enabled event form requires one | No dedicated logo is currently delivered. Confirm field requirement before creating/selecting one. |

Titles/descriptions should state this is a local prototype demonstrated using
synthetic data. No customer, benchmark, revenue, production-fix or universal
compatibility claim is justified. The exact asset hashes and publication holds
travel with the package.

## Deployment feasibility

The safest feasible public demo is the reviewed recording plus source/local-run
instructions. An interactive Internet deployment is **not recommended for this
submission window**. This is based on current executable boundaries, not a new
feature request:

| Component | Current implementation | Consequence for hosting |
|---|---|---|
| FastAPI | Binds 127.0.0.1:8000; local token and fixed Host/Origin sets | A public domain/proxy requires a separately reviewed authentication, TLS, proxy and Origin design. Disabling guards would remove tested protections. |
| SQLite | Local case store with revisions and atomic writes | Durable storage, backup/restore, resource limits and operational ownership are needed; current cases are not tenant-isolated accounts. |
| Next.js | Binds 127.0.0.1:3000; browser fetches a fixed loopback backend | Hosting the UI alone would point each judge's browser at their own machine. Static hosting does not turn it into a usable hosted application. |
| Token | Single operator, memory-only UI token; no accounts/expiry/role system | Sharing one public bearer token is not a multi-user security design. |
| Uploads | 10 MiB source limit, 5,000 records, bounded parsing/redaction and internal-only refs | Local malicious-input tests do not replace public rate limits, resource quotas, abuse handling or tenant controls. |
| MCP | Official SDK stdio subprocess to fixed local backend | It is not remotely routable MCP; keep it with the judge's local installation. |

Do not expose the backend through a tunnel, change bindings to 0.0.0.0, remove
Host/Origin checks or ship a public shared token to obtain a demo URL.
Hosted auth, tenancy, reverse-proxy configuration and operational infrastructure
would expand scope and require their own design, authorization and tests.

Fallback: extract the reviewed package, install the exact locks on the documented
Windows runtime, execute D01/D02 locally and inspect evidence; use the MP4, PDF and
raw browser recordings offline when live setup is unavailable. This fallback is
technically prepared, but acceptance of a local-run alternative must be confirmed
against the organizer's actual enabled form. Do not invent a deployment URL.

## Approval boundaries

- Select a public software license, if desired, and approve the resulting commit.
- Confirm applicable Remotion eligibility and Windows/Office entitlement; clear
  or replace desktop synthetic narration before distributing the video.
- Approve the exact GitHub commit/refs and any later main merge separately.
- Approve specific YouTube/document-host uploads and sharing settings.
- Approve any future public deployment only after its separate security design.
- Review final form fields, terms, automatic Marketplace publication and content;
  explicitly authorize submission. Preparation does not authorize clicking submit.

No external publication action has been executed by this plan.
