# T08 pitch deck review

Accepted output directory: `artifacts/t08/deck/v5/`.
Recorded application: `ed232255f09da83f684c8803f4bb862816e4443a`.
Capture source: the passed `artifacts/t08/captures/final/run-1/` rehearsal.

## Executed checks

- Native PowerPoint 16.0 generated and reopened the final sanitized PPTX.
- Exactly 8 slides and 8 speaker-note parts; 37 editable text runs.
- Four screenshots embedded byte-for-byte from the real accepted capture files.
- Zero external package relationships or personal filesystem-path hits.
- Core author/last editor set to `FlowTrace project`; Company, Manager and
  Template metadata cleared. PDF Author verified as `FlowTrace project`.
- All native text bounds fit their authored boxes; no overflow detected.
- Follow-up horizontal review checked all 37 `BoundWidth` values against their
  authored widths; all fit. Slide 4's complete title occupies 676.565 points
  inside an 864-point box, ending at pixel 1449 on the 1920-pixel canvas. The
  source builder now rejects horizontal as well as vertical overflow. No visual
  revision or re-export was required for this diagnostic guard.
- All 8 final slide renders inspected at 1920 × 1080. Titles, body text, source
  screenshots and caveats fit without unintended overlap or clipping.
- Exported PDF contains 8 pages. Its bytes contain no detected personal path or
  workspace-user identifier. No production credential is shown in the captures.

The slide sequence is problem, solution, failing trace, evidence/explanation,
executed correction, shared interfaces, target users/uncertainty and vision with
disclosure. Native text summarizes evidence; the original screenshot remains
embedded at full resolution for close inspection. The screenshots are captures,
not mocked UI or proof of production correctness.

## Output identities

| File | SHA-256 |
|---|---|
| `FlowTrace-T08-Pitch.pptx` | `baf086dc48a081344386b63789665dbf1603decfc429028973228d3f59f91d92` |
| `FlowTrace-T08-Pitch.pdf` | `644d0f35bc477f677905bc596a8600b83bc900e9df0fc107b1518b603d719e51` |

Image hashes and shape bounds are in generated `package-verification.json` and
`text-bounds.json`. Other Office versions, Google Slides import, LibreOffice and
screen-reader operation were not tested. The PDF is the offline visual fallback;
the PPTX and JSON/PowerShell/Python source remain editable.

## Failed attempts retained

The first native automation attempt could not set Office metadata through its
late-bound property accessor. Metadata is now sanitized in the package before
reopening/export. A second attempt revealed Office auto-resizing text boxes;
explicit final geometry and disabled autofit corrected the actual overflow. A
diagnostic repeat confirmed the geometry issue. A fourth attempt serialized
metadata XML with changed namespace prefixes and PowerPoint rejected reopening.
The sanitizer now preserves original namespace declarations and QName values,
and the fifth build reopened and rendered successfully. None of the failed
attempts is presented as a valid deliverable. No application code changed.
