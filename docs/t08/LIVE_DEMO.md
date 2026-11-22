# Five-minute live demonstration

Source application revision: `ed232255f09da83f684c8803f4bb862816e4443a`.
Audience: developers, integration engineers and IT support analysts. All data is
synthetic. This script is a presenter guide, not a claim that a human rehearsal
has been timed. Executed automated rehearsals are reported separately.

## Before the clock starts

Follow [T07 setup](../T07_REPRODUCTION.md). Confirm the release source hashes and
that ports 8000/3000 are free. In the first terminal, choose a new safe session
label and generate a private local token:

```powershell
$env:FLOWTRACE_T08_SESSION = 'live-' + (Get-Date -Format 'yyyyMMdd-HHmmss')
$env:FLOWTRACE_T08_RUN = 'run-1'
$env:FLOWTRACE_E2E_TOKEN = (.venv/Scripts/python.exe -c 'import secrets; print(secrets.token_urlsafe(32))')
Set-Clipboard -Value $env:FLOWTRACE_E2E_TOKEN
.venv/Scripts/python.exe scripts/t08_browser_backend.py
```

This helper executes D01/D02 and imports the synthetic missing-ID control into
one fresh temporary database. It uses only bundled event-branch code. Its
`artifacts/t08/captures/<session>/run-1/current.json` identifies the cases and
preserves the separate execution report. Existing execution directories are
rejected. The database lasts only while this helper runs; report/capture files
remain after shutdown. Keep that terminal running.

In a second terminal start `npm.cmd --prefix web run start`. Open the workspace,
paste the private token and open the printed case IDs at revision 1. Keep the
separate execution report available. To invoke the actual SDK from a third
terminal, set the same `FLOWTRACE_T08_SESSION`, `FLOWTRACE_T08_RUN` and private
`FLOWTRACE_E2E_TOKEN` values, then run:

```powershell
.venv/Scripts/python.exe scripts/t08_sdk.py
```

Supply the same token privately; do not generate a different one for the client.
The SDK helper reads those same case IDs and compares all three tools with real
REST evidence. The uncertainty control's configured business-candidate analysis
is shown through the SDK; the UI demonstrates its missing-identifier state,
without claiming a candidate-configuration editor. Automated browser commands
are recorded in [T08 results](../T08_DEMO_READINESS.md).

Enter the token before screen sharing or recording; do not show environment
variables, clipboard contents, terminal history or private filesystem paths.
Close unrelated tabs and notifications. Use 1920×1080, readable zoom and the
existing graph fit/zoom controls. Do not use a mock API or canned response.

## Presenter script and actions

| Clock | Show / action | English narration |
|---|---|---|
| 0:00–0:30 | Workspace, D01 case identity and revision | “An order failed. An error message tells us something went wrong, but support still needs to understand which request differed from which expectation. FlowTrace brings the transaction, its contract and inspectable evidence into one local case. Trace it. Understand it. Fix it.” |
| 0:30–1:05 | Select D01 transaction, graph and Payments request | “This is an actual execution of three bundled synthetic services. Here we see four captured events. Orders calls Payments; Payments rejects the request, and Orders returns a failure. The graph shows only observed events and relationships supported by identifiers. Sharing a trace ID alone does not prove causality.” |
| 1:05–1:50 | Select `REQ_REQUIRED_FIELD`; Inspect observation, then Inspect expectation | “The payment request contains an order ID and an amount. It does not contain currency. This contract requires currency. These are separate sources: the observed request and the declared expectation. We can open the exact source locator and contract constraint, with their evidence identifiers and hashes. The finding points to `/currency`; it is not a guess based on an error message.” |
| 1:50–2:35 | Understand It; expand Technical detail and workflow applicability | “Understanding is the central experience. What happened? A required field was absent in this captured payment request. What was expected? The selected contract required it. What does that prove? A supported contract discrepancy in this case. What should we investigate next? The mapping into the downstream request. The imported evidence does not identify a source-code line or prove a production root cause. Inventory is conditional on successful payment, so it is not applicable here. We do not report a second, invented Inventory failure.” |
| 2:35–3:05 | Missing-ID control; unresolved/insufficient result | “Now remove the identifiers we would need to establish the relationship. FlowTrace keeps the uncertainty visible. Nearby timestamps are not enough to invent a service hop. This tells the analyst what additional evidence to request instead of presenting a confident story.” |
| 3:05–4:00 | Open freshly executed D02, its six-node graph; show separate harness assertions | “For the correction, the bundled sandbox forwards currency, resets its state and executes again. We did not edit a saved log and call that a fix. Payments succeeds, Inventory is invoked, and Orders completes. The corrected case has no violations in the supported checks. That result is schema validation. Separately, this real harness report records passing integration assertions for this controlled sandbox. Imported UI results still say not tested at schema-only scope; they do not automatically become proof of a production fix.” |
| 4:00–4:35 | Actual SDK results: tool discovery, case/revision and evidence parity | “The same investigation is available through three official-SDK MCP tools: load investigation, investigate failure and get evidence. The case, revision, finding and evidence identifiers agree with REST. The visual workspace works without an external AI account. An AI client can consume the structured results; it is not required for deterministic validation.” |
| 4:35–5:00 | Closing slide / workspace | “FlowTrace is for developers and IT analysts who need a defensible handoff: the observation, the expectation, what differs and what remains unknown. This is a local P0 preview with a bounded JSON and OpenAPI profile. Planning and a separate private prototype predated the event and remain disclosed. Our next validation step is a user independently investigating a sanitized real case. Trace it. Understand it. Fix it.” |

If the live SDK client is unavailable, explicitly show the recorded SDK results
and say they are from the timestamped rehearsal, not a live tool call. Never imply
universal desktop-client compatibility.

## Reset and evidence handling

1. End the current local demo server normally with Ctrl+C. Preserve its execution report and recording. The temporary rehearsal
   database is discarded when the helper closes; the reports retain the evidence.
2. Choose a new `FLOWTRACE_T08_SESSION` label and start
   `scripts/t08_browser_backend.py` again. It creates a fresh temporary database,
   reruns both service scenarios and rebuilds the missing-ID control. Existing
   session/run directories are rejected rather than overwritten.
3. Clear the UI session, enter the new private token if changed, and open the new
   case IDs. D01 and D02 must remain separate cases at revision 1.
4. Recreate the uncertainty control and run the real SDK sequence using the T08
   rehearsal runner when rehearsing the complete automated journey.
5. Retain timestamps, source revision, source/input/output hashes, screenshots and
   the SDK result summary together. Synthetic event timestamps are not recording
   timestamps. A reset is fresh execution, not deletion of an inconvenient result.

## Offline fallback

Keep the rendered MP4, subtitles, pitch deck and original Playwright recordings
on the presentation machine. Open the local files without a network connection.
Introduce them as: “This is a recording of release candidate ed23225 from our
timestamped local rehearsal using synthetic data.” The product video is edited
and narrated; the original browser captures are separate source evidence.

If playback fails, use the local deck/PDF and original screenshots. Show exact
request/contract evidence plus the preserved execution assertions. Do not claim
that static images or report excerpts are live interactions. The fallback is not
a substitute for the recorded execution evidence.
