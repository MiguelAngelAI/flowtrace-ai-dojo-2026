# FlowTrace T08 pitch deck

Eight English slides for the local product demonstration. The deck uses native
editable PowerPoint text and speaker notes, with embedded authentic Playwright
captures. It does not reconstruct the application UI as slide shapes.

Demonstrated release: `ed232255f09da83f684c8803f4bb862816e4443a`.
The screenshot input is the accepted T08 rehearsal, not the earlier failed
capture-helper attempt. Source content, claims and disclosure are in `slides.json`.

## Build

From the competitive worktree root, on Windows with installed Microsoft
PowerPoint, Python 3.12 and Segoe UI / Consolas:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File presentation/t08/deck/build.ps1 -CaptureDir artifacts/t08/captures/final/run-1 -OutputDir artifacts/t08/deck/rebuild-1
```

Use a new output directory for subsequent versions. The builder refuses to
overwrite an existing output or read captures outside this checkout. It creates
only its own hidden presentation and leaves any existing PowerPoint presentation
open. No application or video dependency is installed or changed.

Outputs:

- `FlowTrace-T08-Pitch.pptx`: editable text, 8 slides, embedded source images and
  source-cited speaker notes.
- `FlowTrace-T08-Pitch.pdf`: static offline delivery copy.
- `slides/slide-01.png` through `slide-08.png`: native PowerPoint renders at
  1920 × 1080 for visual review.
- `build-report.json`, `package-verification.json`, `text-bounds.json`: output
  hashes, source-image hashes, slide/editability counts and text-overflow checks.

Generated binaries and captures remain under ignored `artifacts/`. Only source
files in this directory are intended for the local commit. Images stay embedded
in the PPTX, so the delivered deck does not depend on a local screenshot path.

## Implementation and review

The installed Presentation skill's visual and editable-evidence guidance was
used. The requested local-only workflow takes precedence over its default Spaces
destination. The bundled Artifact runtime was unavailable; native PowerPoint
automation provides a local editable fallback without external uploads or new
application dependencies. The build uses documented Microsoft
[presentation creation](https://learn.microsoft.com/en-us/office/vba/api/powerpoint.presentations.add),
[editable text](https://learn.microsoft.com/en-us/office/vba/api/powerpoint.shapes.addtextbox),
[embedded pictures](https://learn.microsoft.com/en-us/office/vba/api/powerpoint.shapes.addpicture)
and [export](https://learn.microsoft.com/en-us/office/vba/api/powerpoint.presentation.saveas).

The package verifier sets generic project authorship, removes Company/Manager/
Template metadata, rejects personal filesystem paths and external package
relationships, and checks that the embedded image bytes exactly match the input
captures. It checks 8 slides and 8 speaker-note parts with editable text. The
builder checks rendered text bounds before export. The resulting slide PNGs must
also be visually inspected; these checks alone do not establish presentation
quality or a complete accessibility review.

The deck explicitly distinguishes imported `not_tested / schema_only` findings
from the executed sandbox's `passed / integration_flow` report. It discloses
synthetic data, the limited schema profile, pre-event planning and the separate
private prototype. No customer adoption, revenue, universal detection accuracy,
competitive benchmark, production fix or published deployment is claimed.

Accepted generated deck: `artifacts/t08/deck/v5/`. The exact build command used
`-OutputDir artifacts/t08/deck/v5` and exited 0. PowerPoint 16.0 reopened that
sanitized final PPTX and rendered all eight slides. All eight PNGs were visually
inspected; see [REVIEW.md](REVIEW.md). Earlier failed output directories are kept
as attempt records, not deliverables.
