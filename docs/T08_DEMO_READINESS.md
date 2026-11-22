# T08 product demonstration and pitch

Status: **completed / PASS for the automated T08 acceptance gates and local
presentation deliverables**. Human spoken rehearsal remains NOT RUN. The portable
[evidence manifest](evidence/T08_VERIFICATION.json) records commands, results,
source integrity and artifact hashes.

Recorded application revision: **`ed232255f09da83f684c8803f4bb862816e4443a`**.
Branch: `codex/event-20261120`. Initial HEAD and clean status matched T07; all
86 source hashes in its verification record were checked before production work.
Application code, runtime locks and main remain unchanged. The later T08 commit
contains presentation/capture source and documentation, not a new product version.

## Actual rehearsals

Two complete automated browser/SDK rehearsals passed from reset. These are real
local executions, not simulated API successes or a claim that a human presenter
has already delivered the five-minute narration.

| Rehearsal | Retained directory | Browser duration | Result |
|---|---|---:|---|
| 1 | `artifacts/t08/captures/final/run-1/` | 58.944 seconds | PASS |
| 2 | `artifacts/t08/captures/guarded/run-2/` | 58.465 seconds | PASS |

Each backend starts a new temporary SQLite database, executes fresh D01/D02
sandbox runs and imports a separate synthetic D06 missing-identifier control.
Case IDs differ across rehearsals. Original execution reports, JSONL captures,
contracts, actual assertions and SDK results are preserved. The second startup
also records its 49-file application/runtime hash guard. Both use the same T07
application; the root verification independently checked all 86 T07 source hashes.

Actual scene assertions:

- D01: four observed nodes and three supported relationships; selected
  `REQ_REQUIRED_FIELD` at `/currency`; exact expectation
  `/components/schemas/Input/required/2`; returned source/contract reference IDs
  and displayed excerpts equal the real REST evidence.
- Understand It retains deterministic explanation, uncertainty, evidence and
  `not_tested / schema_only`. Inventory is **not applicable**, with no invented
  missing-step failure.
- D02: newly executed corrected flow; six observed nodes, five supported links,
  zero findings and all workflow steps observed. The separate harness records
  `passed / integration_flow`; the imported UI does not promote this to a trusted
  production-fix badge.
- D06: UI shows missing identifiers/unpaired request and zero causal edges.
  The SDK separately supplies the supported candidate configuration and verifies
  `multiple_business_candidates`, with zero confirmed or inferred edges. No
  candidate-configuration editor is claimed in the UI.
- Official Python SDK 2.3.0 discovers exactly three tools and calls them against
  these same D01/D02 cases. REST/MCP analyses and all **21 / 28 evidence
  references** agree. D06 uncertainty also agrees with the engine result.

Each accepted folder contains nine original **1920×1080 PNGs**, `capture.webm`,
`browser-results.json`, `sdk-results.json`, `execution/run-report.json` and
`execution/D01/` / `execution/D02/` with actual captured evidence. The capture manifest retains
timestamps and hashes. Synthetic event timestamps are separate from actual
execution/recording timestamps. No token-valued configuration was detected in
the accepted JSON outputs. Screenshots are taken after the token input is removed;
only the original browser recording includes masked password entry.

## Reproduction commands

Use [the existing release setup](T07_REPRODUCTION.md). Run one recording at a
time with ports 8000/3000 free. Choose a **new** safe session label each time;
existing execution directories are rejected, not overwritten.

```powershell
$env:FLOWTRACE_T08_SESSION = 'rehearsal-' + (Get-Date -Format 'yyyyMMdd-HHmmss')
$env:FLOWTRACE_T08_RUN = 'run-1'
npm.cmd --prefix web run test:e2e -- --config=playwright.t08.config.ts
$env:FLOWTRACE_T08_RUN = 'run-2'
npm.cmd --prefix web run test:e2e -- --config=playwright.t08.config.ts
```

The exact accepted sessions were `final/run-1` and `guarded/run-2`.
The SDK helper runs within each browser rehearsal using the same ephemeral token
and live case database. `npm.cmd --prefix web run typecheck`, Python compilation
of both capture helpers, and ordinary Playwright discovery passed; the default
suite still discovers only its original 22 tests. `t08.capture.ts` is selected
only by the dedicated T08 configuration. No application change required rerunning
the full T07 regression suite; those results remain dated T07 evidence.

For a presenter-operated session, the full token, backend, frontend, SDK and reset
instructions are in [LIVE_DEMO.md](t08/LIVE_DEMO.md). It also contains the complete
English five-minute narration and an explicitly recorded offline fallback.

## Video and pitch assets

The editable video source is `presentation/t08/video/`, with production
dependencies isolated from the application. The English storyboard, voiceover,
scene timing, capture direction and subtitle plan are in
[VIDEO_PLAN.md](t08/VIDEO_PLAN.md). The video uses authentic accepted Playwright
screenshots with editorial motion and separately labeled execution-report
excerpts. Original browser recordings remain separate evidence; the product video
is an edited recording, not a live session.

The rendered film is `artifacts/t08/video/flowtrace-demo.mp4`: **164.011 seconds,
1920×1080, 30 fps, H.264 video and AAC stereo**, with burned English subtitles.
Rendering exited 0 in 227.172 seconds. Full audio/video decoding exited 0;
frames extracted at 23, 74 and 154 seconds were visually inspected. The separate
Remotion TypeScript check, production bundle and dependency audit passed (zero
reported vulnerabilities). Its pinned Remotion 4.0.545 / React 19.3.1 project,
script and SRT remain editable. No application lock changed.

English speech is locally generated synthetic Windows narration, not the project
owner's recorded voice. All 375 word timings fit their ten scene/audio boundaries;
the ten WAV sources contain non-silent audio without clipped peaks. Full human
listening was NOT RUN. No external audio account or production API is used.

The English eight-slide pitch is available locally as:

- `artifacts/t08/deck/v5/FlowTrace-T08-Pitch.pptx` — editable PowerPoint.
- `artifacts/t08/deck/v5/FlowTrace-T08-Pitch.pdf` — offline static copy.
- `artifacts/t08/deck/v5/slides/` — eight native 1080p preview renders.

Its [source and rebuild instructions](../presentation/t08/deck/README.md) use
installed PowerPoint 16.0, with no new application dependencies or external
uploads. Verification found eight slides, eight note parts, 37 editable text
runs and four byte-identical embedded accepted screenshots. The sanitized final
PPTX reopened in PowerPoint; PDF has eight pages. All eight slide renders were
inspected. No authored text exceeded its box. Generic project metadata replaces
personal Office metadata; no external image links or private paths were detected.

## Limitations, failures and disclosure

- Human spoken five-minute rehearsal: **NOT RUN**. The supplied timed script and
  two automated functional rehearsals do not prove a presenter's delivery pace.
- Windows/Chromium and official Python SDK are the tested environment. Other
  desktop MCP clients and presentation imports into other slide apps were not
  tested. Video editing and narration retain their own documented dependencies.
- All scenarios are synthetic and sandbox-scoped. No production data, arbitrary
  API execution, automatic application patch, hosted LLM or P1 feature was added.
- Earlier capture attempts failed on recording-helper selectors and nested case
  controls; an interrupted pre-guard attempt was also retained. They are excluded
  from accepted captures. Product code was unchanged.
- Earlier deck builds exposed Office metadata/XML namespace and text-format
  automation problems; the final reopened package and reviewed exports replace
  those failed attempts. Video caption/audio timing was checked and corrected
  before accepting the rendered deliverable. Failed attempts are not successes.
- Pre-event planning and the separate November 16 prototype remain disclosed.
  Private prototype code/history and original repositories/backups were not
  accessed or imported. The event baseline's LATE_CAPTURE remains unchanged.
- Captures, databases, audio and rendered binaries remain ignored local artifacts.
  Only reviewed non-sensitive presentation/capture source, documentation and the
  portable evidence manifest are committed.

T09 can use these materials after a separate instruction. Organizer rules,
eligibility, deadline/timezone, registration, licensing and exact submission
requirements remain to be confirmed as recorded in
[SUBMISSION_REQUIREMENTS.md](SUBMISSION_REQUIREMENTS.md). No publication,
deployment, Marketplace listing, submission or merge into main is authorized or
performed by T08.
