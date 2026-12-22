# Development

Follow the [Windows quickstart](../README.md#quickstart) for a fresh installation.
Run commands from the repository root in PowerShell. The [Python lock](../requirements-win-py312.lock)
includes the official MCP SDK and test dependencies. Use Node 22.20 or later
in the 22.x line with the [web lock](../web/package-lock.json).

For backend development, install the project in editable mode after installing
the pinned dependencies. Otherwise, reinstall the package after Python changes
so the CLI and its subprocesses see your edits.

```powershell
.venv/Scripts/python.exe -m pip install --no-deps --no-build-isolation -e .
```

Use `npm.cmd --prefix web run dev` during UI development. Stop it before building
for browser tests. After changing the Pydantic models, regenerate DTOs with
`npm.cmd --prefix web run schemas` and review the diff. The generator uses
[export_web_schemas.py](../scripts/export_web_schemas.py).

## Local sessions and saved cases

The [demo](../README.md#quickstart) starts a new database for each run under
`artifacts/t06/<run-id>/`. Files stay on disk after shutdown. Starting another
demo creates different case IDs.

To keep your own cases across restarts, follow the same workspace and token
steps, then run the standard backend **instead of** the demo in terminal 2.

```powershell
.venv/Scripts/python.exe -m flowtrace.api.app
```

1. Under **Investigations**, enter a name in **New investigation** and select **Create case**. Save the case ID.
2. Open **Import evidence** and choose files. Select **File type** for each one. For a contract, set **OpenAPI JSON**, **Service**, **Environment** and **API version**. Use matching bindings for its events.
3. Import the files. Check **Source inventory & import diagnostics** for rejected lines. If contracts conflict, select the intended source for the next revision.
4. Choose a transaction. Follow the graph or **Event list** to a finding and compare its observation and expectation. **Open an existing case** lets you return to an earlier revision.

This backend stores cases in `artifacts/data/flowtrace.sqlite3`. Start it from
the same folder next time. Use synthetic or sanitized data and check the
[intake mapping and limits](ARCHITECTURE.md#intake-contract-and-limits) before importing.

### Lost the token?

The browser forgets it on reload. In the backend terminal, press **Ctrl+C**.
If you kept that PowerShell session open, run
`Set-Clipboard -Value $env:FLOWTRACE_LOCAL_TOKEN`, paste it into the workspace
and restart the server. A new demo run prints new IDs. If the shell closed or
the token leaked, generate a new token and update each client. Clear clipboard
history if enabled. Never put the token in a URL, screenshot or tracked file.

## Troubleshooting

| Symptom | Check |
|---|---|
| 403 / authentication rejected | Use the same token in backend, UI and MCP; clear/re-enter the browser session after token rotation. Check the [allowed hosts and origins](ARCHITECTURE.md#local-security-boundary). |
| Host/Origin rejected | Exact local host/port; no public tunnel, proxy or alternate backend destination |
| Server cannot bind | Stop your own server using that port; tests intentionally do not reuse it |
| Revision conflict | Reload current revision before importing; do not retry against a stale base |
| No transaction or uncertain relation | Inspect capture states, bindings and conflicting/missing identifiers; never invent IDs |
| No body verdict | Read the unsupported-schema/availability explanation, content type and selected contract |
| Invalid cursor | Reload the catalog for the same case/revision; rotated tokens invalidate cursors |
| Demo refuses root or output | Run beside pyproject.toml and PUBLIC_BASELINE.md; select a fresh run ID |
| Python import/version mismatch | Use the installed environment's absolute executable and rerun pip check |
| Browser cannot start | Install the pinned Playwright Chromium and use the built UI |
| Schema check fails on Windows | Check `git ls-files --eol web/lib/generated.ts web/lib/schema.json` for `w/lf`. Preserve local edits before regenerating. Review remaining differences against the Python models. |

## Verification

Stop both servers first. The tests own ports 8000 and 3000. For the first
browser run, install Chromium from `web/` with
`npx.cmd --no-install playwright install chromium`, then return to the root.

```powershell
.venv/Scripts/python.exe -m pip check
.venv/Scripts/python.exe scripts/check_repository_docs.py
.venv/Scripts/python.exe -m pytest -q
npm.cmd --prefix web run schemas:check
npm.cmd --prefix web run typecheck
npm.cmd --prefix web run test:unit
npm.cmd --prefix web run build
npm.cmd --prefix web run test:e2e
npm.cmd --prefix web run test:e2e -- --config=playwright.t06.config.ts
```

The backend suite includes actual MCP stdio and REST parity, executed D01/D02,
negative controls, token/Host/Origin, internal refs, redaction, source isolation,
import rollback/restart, conflicts/retries/skew and schema support. The regular
browser suite covers import, graph, keyboard/evidence selection, unknown/error
states and accessibility checks; T06 adds the actual failed/corrected service flow.
Use [scenario gates](DEMO_SCENARIOS.md) to choose focused checks after code changes.

Tests use disposable databases and synthetic input. Some helpers reuse report
paths under `artifacts/` and `output/playwright/`. Run in a fresh checkout to
preserve earlier recordings. `FLOWTRACE_E2E_RUN` labels the regular suite only.
Keep all demo and test traffic on loopback.

## Reproduce the checkout failure

`.venv/Scripts/python.exe -m flowtrace.demo.run` executes both bundled flows and
prints a new report location. Add `--run-id <new-lowercase-label>` for a stable
new name. Existing output directories are rejected. Add `--serve`, after setting
`FLOWTRACE_LOCAL_TOKEN`, to expose those cases at the fixed local backend while
the UI runs as described in the README.

D01 omits currency when Orders calls Payments; Payments returns 422 and Orders
returns 502. Inspect the request discrepancy at `/currency`, whose executed
contract constraint is `/components/schemas/Input/required/2`. The foundational
fixture's Payment-schema pointer differs; do not substitute one for the other.
There are four observed nodes and three supported edges. Inventory is not applicable.

D02 changes the bundled mapping, resets service state and actually executes again:
six observations/five edges, no supported schema violations, and separate passed
sandbox integration assertions. Reports identify actual execution times separately
from synthetic event timestamps. The local unsigned report is not imported as
proof of a fix; UI/MCP retains `not_tested / schema_only`.

## MCP

Configure a stdio-capable client to launch an **absolute** installed interpreter
path with `["-m", "flowtrace.mcp.server"]`. Supply
`FLOWTRACE_BACKEND_URL=http://127.0.0.1:8000` and the private
`FLOWTRACE_LOCAL_TOKEN` used by the already-running backend via the client's
private environment/secret mechanism. Do not share a JSON config containing the
token. The adapter accepts only the loopback URL above.

Resolve the executable with `(Resolve-Path .venv/Scripts/python.exe).Path`.
A client launched from a different shell does not inherit the backend shell's
environment. Supply the same token through the client's private configuration.

Each tool accepts a named `request` object. To load the separate foundation
sample with `load_investigation`, send the following arguments.

```json
{"request":{"bundle_id":"foundation-demo"}}
```

The backend loads the bundled synthetic foundation case idempotently under that
fixed ID. It rejects arbitrary bundle names. For D01 or D02, use the case ID
from the running demo and request its transaction catalog. Replace the placeholder
in these `load_investigation` arguments.

```json
{"request":{"investigation_id":"<case ID from the running demo>","revision":1,"catalog":"transactions"}}
```

Pass a transaction selector from the catalog to `investigate_failure`, then pass
the evidence IDs from its analysis to
`get_evidence`. Both require the same case/revision. Do not guess IDs, mix
revisions or accept an envelope whose `error` is populated.

[transport.py](../backend/flowtrace/domain/transport.py) and
[T04_SCHEMAS.json](evidence/T04_SCHEMAS.json) define exact fields and bounds.
[The SDK smoke](../scripts/mcp_smoke.py) exercises a foundation probe, not the three
product tools. [The recorded-case client](../scripts/t08_sdk.py) is the product example;
`.venv/Scripts/python.exe -m pytest -q tests/test_interfaces.py tests/test_demo_interfaces.py tests/test_mcp.py`
runs actual transport and sandbox parity checks. Python SDK 2.3.0 was tested;
desktop host setup varies and remains unverified.

## Historical material

See the [event record](HACKATHON.md#historical-reproduction) for recording,
package rebuild, performance measurements and access to archived documentation.
