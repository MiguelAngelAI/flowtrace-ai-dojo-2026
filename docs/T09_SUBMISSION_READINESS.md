# T09 final package and submission readiness

**Overall: PARTIAL. Local technical preparation passes; publication and final
submission clearance remain pending.** No push, merge, deployment, upload,
Marketplace publication or submission occurred. This report does not authorize
any of those actions.

T09 started from clean `cb9c28a64824b330e2a2e1abd60f39e67145221e` on
`codex/event-20261120`. The demonstrated application remains
`ed232255f09da83f684c8803f4bb862816e4443a`. Main stays at the original
`8fd506fccaa617f0dd47f9db4d455c5e695f044d` baseline. The final T09 source
commit is the commit containing this report; the package records that SHA in
`PACKAGE.json` without pretending a document can contain its own commit hash.

## Reviewer package

Final output location: `artifacts/t09/flowtrace-t09-review/` and
`artifacts/t09/flowtrace-t09-review.zip`. Its adjacent
`flowtrace-t09-review.verification.json` records exact SHA, byte size, source
commit and per-entry verification. These ignored local files are generated
after the source commit; they are not a hosted download URL.

| Path inside package | Content |
|---|---|
| `README-FIRST.md`, `PACKAGE.json` | Entry point, exact source/recording/baseline identities and distribution holds |
| `source/` | Committed application, tests/synthetic fixtures, locks, instructions, presentation source and disclosure/evidence docs |
| `media/flowtrace-demo.mp4` | Accepted 164.011-second 1080p edited video, synthetic English narration; public narration rights unresolved |
| `media/FlowTrace-T08-Pitch.pptx` | Eight-slide editable English pitch |
| `media/FlowTrace-T08-Pitch.pdf` | Eight-page static fallback |
| `media/subtitles.srt` | Editable English subtitle sidecar |
| `evidence/rehearsal-1/`, `evidence/rehearsal-2/` | 18 original screenshots, two raw recordings, portable SDK/browser results and actual synthetic D01/D02 observations/contracts/reports |
| `evidence/package-install/` | Five new screenshots and separate actual D01/D02 report from the clean installation |
| `history/commits.tsv`, `history/baseline-to-candidate.patch` | Readable event history/delta; no private history or backup bundle |
| `FILES.json` | Sizes and SHA-256 for every payload file; the index excludes itself |

No .git, virtualenv, node_modules, .next, database, environment/token file,
private backup, raw installation log, font file, browser or FFmpeg executable
is included. The source archive is not an offline installer: prerequisites and
upstream dependency downloads are still required. The package is for review;
it does not resolve the license/media decisions below.

Rebuild from a clean committed event worktree with a new output name:

```powershell
.venv/Scripts/python.exe scripts/t09_package.py --ref HEAD --output artifacts/t09/new-reviewed-package
```

The builder refuses existing output and paths outside the designated artifact
area. It checks all 86 T07 source hashes, accepted-media hashes, safe entry names,
the scoped secret/path scan, ZIP CRC and byte identity of every written entry.
It never fetches private history, installs dependencies, publishes or changes Git.
The preflight build from T08 passed before the final documentation commit.
Final package identity/verification and the post-package smoke are retained in
the adjacent local evidence files and final task report.

## Actual clean installation and tests

The [portable verification manifest](evidence/T09_VERIFICATION.json) contains
the executed command records, timestamps, hashes and detailed results.
The [reproduction guide](T09_REPRODUCTION.md) supplies install/start/MCP/demo
instructions and troubleshooting.

| Check | Executed result |
|---|---|
| Fresh source archive/environment | 169 T08 files; no inherited .git, venv or node_modules; all source bytes unchanged afterward |
| Python dependencies | 48 hash-required PyPI wheels; new Python 3.12.6 venv; non-editable project wheel; 28 installed sources matched |
| Frontend install | Fresh npm ci, 95 packages; pinned lock retained |
| Schema, TypeScript, production Next build, pip check | PASS |
| Frontend unit tests | 8 passed |
| Backend suite | 299 passed, 55.21 seconds; no failures/errors/skips |
| Actual Chromium regression journey | 22 passed, 51.783 seconds; no skipped/unexpected/flaky |
| Fresh D01/D02 Chromium journey | 2 passed, 10.056 seconds; exact source/contract/Inventory evidence |
| Actual official MCP SDK | 2.3.0, three tools, REST parity, 21/28 D01/D02 evidence references |
| Standalone demo | Real expected-failing D01 and corrected D02 executed/imported; assertions exit 0 |

All 16 recorded clean-install/check commands exited 0. No installation workaround,
source repair or dependency substitution was required. T09 changes documentation,
not the tested application. The T07 performance measurements were not repeated;
they remain dated T07 evidence. OS and browser runtimes were preinstalled;
this is not a clean-OS or cross-platform certification.

## Source and asset review

The public starting commit and full event ancestry are preserved. The initial
reachable-history scan covered 11 commits and 242 distinct blobs. Four matches
were reviewed as synthetic security controls, not real credentials or personal
paths. The final source audit accounts separately for T09 notices, documents
and the packaging helper; exact final counts are in the package audit sidecar.
No private pre-event commit is present in this repository. Original repositories
and backups were not accessed or changed.

T08 evidence recheck matched all 81 retained artifact hashes and all 86 T07
tested source hashes. File checks confirmed:

- MP4: **22,014,592 bytes**, ISO media signature and exact accepted decoded-video
  hash; 1920x1080, 30 fps, H.264/AAC, 164.011 seconds.
- PPTX: **623,872 bytes**, readable OOXML ZIP, CRC pass and eight slide XML parts.
- PDF: **499,738 bytes**, valid header/trailer and eight page objects.
- All 18 original PNGs: actual PNG files, 1920x1080, expected hashes.

The T08 native PowerPoint reopen, visual slide review and complete MP4 stream
decode remain valid for these identical bytes. The five new installation
screenshots are distinct T09 evidence. No mock product responses were substituted.

## Publication and deployment decision

Use the [exact GitHub/media publication plan](T09_PUBLICATION_PLAN.md):
explicit approved event-branch and baseline-tag refs, no force or broad push,
followed by a separately approved merge commit if main must present the product.
The existing public repository URL is real, but it currently serves the planning
baseline. The proposed implementation branch, video and deck URLs are **missing**
until authorized hosting and anonymous-access checks actually happen.

Do not deploy the current application directly to the Internet. The browser and
MCP are fixed to a loopback backend; the token, Host/Origin checks and SQLite
model assume a local single operator. Use the cleared recording plus reproducible
local package as the safest feasible public demonstration. A public interactive
service would require new auth/tenancy/proxy/storage/abuse-control design and
testing, outside T09.

## Submission fields and priorities

The official [event page](https://www.trydojo.io/hackathons/dojo-ai-hack) public
metadata corroborates **November 22, 2026 at 23:59 Costa Rica**
(`2026-11-23T05:59Z`). Registration is publicly listed as closing November 20;
the user's existing registration/captain status is not verified.
Submission automatically publishes to Marketplace.

[T09_SUBMISSION_DRAFT.md](T09_SUBMISSION_DRAFT.md) provides all ten requested
English text sections, the **452-character** description and a table of actual
public built-in field labels/rules. The authenticated active event form was
not observed: custom fields, enabled-field overrides, track choice and legal
acknowledgments remain unknown. Default component rules are not misrepresented
as confirmed active requirements.

| Priority | Remaining check/action | Status |
|---|---|---|
| P0 | Confirm existing event registration, captain/team and eligible track | Owner action; registration cutoff already passed |
| P0 | Inspect active submission form/custom questions and accepted local-run alternative | Unverified; no save/submit attempted |
| P0 | Choose/approve project distribution license, if required | No project license selected |
| P0 | Confirm Remotion eligibility and Windows/Office entitlement; clear or replace Zira narration | [License review](T09_LICENSE_REVIEW.md); public media clearance PARTIAL |
| P0 | Approve and publish exact implementation Git refs; verify anonymous source | Prepared only; current public main is baseline |
| P0 | Approve video/deck hosting after clearance; record actual playable/viewable links | URLs missing |
| P0 if enabled | Supply approved original logo/banner | No dedicated files delivered; authentic screenshot can be reviewed for banner use |
| P0 | Review final copy, terms, visibility and automatic Marketplace publication; authorize submit | Not authorized by T09 |
| P1 | Human listen-through and five-minute spoken rehearsal | NOT RUN; technical rehearsals do not establish presenter pace |
| P1 | After authorized hosting, check every submitted URL signed out | NOT RUN; hosting not performed |
| P0 at submission | Record actual receipt, timestamp and published project URL before deadline | NOT SUBMITTED |

The license inventory covers 48 Python distributions, 152 frontend lock locations
and 298 video lock locations. Dependencies are not all MIT; Remotion has custom
terms, native libraries include copyleft obligations, and desktop voice output
rights were not established. Notices preserve the copied component's provenance,
without choosing a public license for FlowTrace. Nothing here certifies a paid
Marketplace installer.

## Integrity and stopping point

Pre-event planning and the separate November 16 prototype remain disclosed.
The late event capture is unchanged; no history or timestamp was rewritten.
Codex assisted implementation, review, tests and packaging; task prompts'
model requests are not treated as per-run telemetry. No P1/P2 functionality,
application redesign, private code import or production API access was added.

Local technical preparation is complete. Overall T09 remains PARTIAL because
the external requirements and rights decisions above are unresolved.
Stop before publication or submission; there is no receipt or invented hosted URL.
