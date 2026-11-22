# FlowTrace product video

Format: **1920 x 1080, 30 fps, 164 seconds (2:44)**. Recorded application revision: `ed232255f09da83f684c8803f4bb862816e4443a`. This is an edited presentation of authentic Playwright captures, not a live execution.

## Visual direction

Dark canvas (#09111d), restrained blue (#83b4ff), pale type (#eef4fc), Segoe UI/Arial and generous margins. The product is the visual subject. Use short cuts and a slow camera move over the existing Understand It panel. Do not redraw the application, change evidence, or add fabricated controls. Evidence views are enlarged/cropped only for readability. Editorial report and MCP cards are explicitly labeled and are not presented as application screens.

The English narration uses the local Microsoft Zira Desktop synthetic voice. No external voice service, account, music, paid asset or production API was used. Optional human rerecording can replace the ten WAV files without changing the product captures.

## Storyboard and screen capture plan

| Scene | Seconds | Screen / editorial purpose |
|---|---|---|
| 01 | 0-12 | **An error is only the beginning.** - `d01-graph.png`; actual workspace / graph framing |
| 02 | 12-29 | **Trace the observed transaction.** - `d01-graph.png`; actual workspace / graph framing |
| 03 | 29-47 | **The request is missing currency.** - `d01-observation.png`; right framing |
| 04 | 47-63 | **The contract supplies the expectation.** - `d01-contract.png`; right framing |
| 05 | 63-83 | **Understand the difference.** - `d01-understand.png`; understand framing |
| 06 | 83-98 | **A missing event is not another failure.** - `d01-inventory.png`; inventory framing |
| 07 | 98-116 | **Execute the controlled correction.** - `d02-graph.png`; full framing |
| 08 | 116-134 | **Verification has a scope.** - `d02-graph.png`; report framing |
| 09 | 134-150 | **One investigation. Two interfaces.** - `uncertainty.png`; tools framing |
| 10 | 150-164 | **Trace it. Understand it. Fix it.** - `d01-graph.png`; close framing |

All images come from accepted `artifacts/t08/captures/final/run-1/`. The source `asset-manifest.json` records SHA-256 digests. The first failed capture attempts are excluded. Raw real-browser recordings provide a separate offline fallback; this narrated film uses the accepted still captures for readable evidence holds.

## Complete English voiceover

### 0-12 seconds - An error is only the beginning.

An order failed. The error is visible, but the explanation is scattered. FlowTrace brings the transaction, its contract, and the supporting evidence into one local investigation workspace.

### 12-29 seconds - Trace the observed transaction.

This is a recorded investigation of a real, synthetic sandbox run. Orders calls Payments. Payments rejects the request, and Orders returns an error. Every observed node links back to captured source evidence. The graph does not invent a missing hop.

### 29-47 seconds - The request is missing currency.

The selected finding identifies a required field: currency. Open the observation to inspect the actual Payments request. It contains an order identifier and an amount, but no currency. The source locator and hashes preserve where this observation came from.

### 47-63 seconds - The contract supplies the expectation.

Now open the expectation. The selected OpenAPI contract requires currency. This is a traceable discrepancy between a captured request and a declared contract. It is not a guess from an error message, and it does not prove a universal root cause.

### 63-83 seconds - Understand the difference.

Understand It connects what happened, what was expected, and what differs. It keeps the evidence, uncertainty, and next investigation step together. These technical explanations come from the deterministic engine. No external AI account is needed to investigate this case in the standalone workspace.

### 83-98 seconds - A missing event is not another failure.

Inventory is configured to run only after successful payment. Here payment failed, so Inventory is not applicable. FlowTrace does not report it as an independent missing or failed step. That distinction prevents a misleading escalation.

### 98-116 seconds - Execute the controlled correction.

The developer harness corrects the controlled mapping and runs the services again from reset. Currency now reaches Payments. Payments and Inventory succeed, and Orders confirms. The corrected case shows six observed events and five supported relationships, with no violations in the supported checks.

### 116-134 seconds - Verification has a scope.

Schema compatibility alone is not a verified fix. Imported investigations still say not tested and schema only. The separate execution report records the corrected sandbox integration passing its assertions. That verifies this exercised local flow, not a production deployment.

### 134-150 seconds - One investigation. Two interfaces.

The same engine serves the visual workspace and three MCP tools. A real Python SDK client checks matching facts and evidence. When identifiers are missing or ambiguous, uncertainty remains visible rather than becoming an invented causal link.

### 150-164 seconds - Trace it. Understand it. Fix it.

FlowTrace is a local prototype for developers and integration analysts. Planning and a separate prototype predate the event. This recording demonstrates the event release candidate, with synthetic evidence and explicit limits.

## Subtitle plan

Full English subtitles are burned into the video and also supplied as editable SRT and JSON. Source JSON follows the Remotion Caption shape. Windows SAPI speech-progress callbacks establish word positions using an explicit 16 kHz mono PCM output format. Every token is asserted to have increasing, nonnegative times within its actual WAV duration; every WAV fits its scene. Caption pages hold roughly seven words / 2.3 seconds; the text is unstyled, high-contrast and centered below the product capture. No subtitle implies a live action or production verification.

An initial default-format SAPI attempt produced timestamps longer than its 22.05 kHz WAV. It was rejected before rendering. Explicit 16 kHz generation and complete timeline regeneration corrected the mismatch. SRT grouping is for editor import; the on-screen Basic Captions element may wrap/group words differently.

## Truth and scope controls

- The missing currency is a captured request vs selected contract discrepancy, not a universal root-cause claim.
- Inventory is conditionally not applicable after payment failure.
- D02 was really executed in the bundled sandbox; its separate report says `passed / integration_flow`. UI/MCP imported analysis remains `not_tested / schema_only`.
- The report card is generated from the accepted run report, not a simulated API response.
- MCP narration refers to actual official-SDK parity calls, not an untested desktop client.
- The uncertainty capture does not imply that the UI contains an inference-configuration editor.
- Closing disclosure retains pre-event planning and the separate pre-event prototype.
- No customers, revenue, comparative benchmarks, universal accuracy or production deployment are claimed.
