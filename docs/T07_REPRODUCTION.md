# Reproduce the local release candidate

Use the exact commit identified by the [release record](T07_RELEASE_READINESS.md)
and its accompanying commit report. The event implementation is local; public
`main` remains the documentation baseline. These instructions do not authorize a
push or deployment. Do not use the separate pre-event prototype.

## Clean Windows setup

Tested: Windows 11 x64, Python 3.12.6, Node 22.20.0, npm 10.9.3 and Git
2.51.0.windows.2. Use a new checkout/directory with no existing `.venv`, from its
root in PowerShell. Do not overwrite another checkout or its environments.

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip download --index-url https://pypi.org/simple --require-hashes --only-binary=:all: -r requirements-win-py312.lock --dest artifacts/t07/downloaded-wheels
.venv/Scripts/python.exe -m pip install --no-index --find-links artifacts/t07/downloaded-wheels --require-hashes --only-binary=:all: -r requirements-win-py312.lock
.venv/Scripts/python.exe -m pip install --no-deps --no-build-isolation .
.venv/Scripts/python.exe -m pip check
npm.cmd --prefix web ci --no-audit --no-fund
npm.cmd --prefix web run schemas:check
npm.cmd --prefix web run typecheck
npm.cmd --prefix web run test:unit
npm.cmd --prefix web run build
```

The hash lock includes the official MCP SDK and test requirements. Installing the
project alone does not install that entire environment. The tested project install
is a wheel, not an editable link to the original checkout. If source changes,
reinstall the wheel before testing. The release verification used a fresh venv
and an existing hash-verified wheelhouse; a separate PyPI download also retrieved
all 48 locked distributions successfully. Browser binaries and OS runtimes were
already installed: this is a clean project setup, not a clean Windows image.

For a machine without Chromium, install the locked Playwright browser first:

```powershell
Push-Location web
npx.cmd --no-install playwright install chromium
Pop-Location
```

That browser-download step was not repeated for T07. The installed Chromium
159.0.8154.6 actually executed every browser check. Dependency/browser installation
requires network access; application correctness and the synthetic demo require
no external AI account or paid model.

## Automated gates

Keep loopback ports 8000 and 3000 free. Playwright refuses to reuse an existing
server and starts production Next plus disposable Uvicorn/SQLite with a generated
session token. Do not run browser suites concurrently.

```powershell
.venv/Scripts/python.exe -m pytest -q --junitxml=artifacts/t07-pytest.xml
npm.cmd --prefix web run test:e2e
npm.cmd --prefix web run test:e2e -- --config=playwright.t06.config.ts
.venv/Scripts/python.exe scripts/t07_performance.py
npm.cmd --prefix web run test:e2e -- --config=playwright.t07.config.ts
npm.cmd --prefix web audit --json
```

Pytest includes actual spawned SDK discovery/tool calls, authentication failures,
REST parity, database restart/rollback and executed D01/D02. The ordinary browser
suite imports synthetic saved observations. The T06 browser suite separately
executes the three services and opens those newly created cases. The T07 suite
imports a generated 200-event case, measures selection-to-render, exercises zoom
and keyboard evidence inspection, and takes a real screenshot. Performance JSON,
browser results and synthetic runtime databases stay under ignored `artifacts/`
and `output/`. Run the performance script before its browser suite.

## Interactive failing and corrected demo

In the first terminal, generate a local token and copy it privately for the UI.
It must not be saved in a file, URL, commit or screenshot. For PowerShell, this
copies it without printing it:

```powershell
$env:FLOWTRACE_LOCAL_TOKEN = (.venv/Scripts/python.exe -c 'import secrets; print(secrets.token_urlsafe(32))')
Set-Clipboard -Value $env:FLOWTRACE_LOCAL_TOKEN
.venv/Scripts/python.exe -m flowtrace.demo.run --serve
```

In a second terminal in the same checkout:

```powershell
npm.cmd --prefix web run start
```

Open `http://127.0.0.1:3000`, paste the token, select **Use token**, and clear the
clipboard when finished. Open either printed case ID at revision 1. Select its
`trace_id` transaction. D01 has four observed nodes: Payments rejects missing
`currency`, Orders fails, and Inventory is **not applicable**. Select
`REQ_REQUIRED_FIELD`, **Inspect observation**, then **Inspect expectation**; the
contract locator is `/components/schemas/Input/required/2`. D02 has six observed
nodes, five confirmed links and zero findings in supported checks. Open Inventory
through the keyboard event list to inspect its actual request.

The standalone command below also executes/imports both cases and writes the
separate assertion report without starting an operator server:

```powershell
.venv/Scripts/python.exe -m flowtrace.demo.run
```

Read its generated `evidence/run-report.json`. D01's expected-failure assertions
pass while its integration outcome remains failed. D02 establishes only a local
synthetic `passed / integration_flow`. Imported UI/MCP analysis remains
`not_tested / schema_only`; it does not trust an uploaded success report. Demo
directories are unique and existing ones are never overwritten.

For an SDK/client connection, inherit the same private `FLOWTRACE_LOCAL_TOKEN`,
set `FLOWTRACE_BACKEND_URL=http://127.0.0.1:8000`, and launch
`.venv/Scripts/python.exe -m flowtrace.mcp.server` as the stdio subprocess. Follow
[the tested MCP configuration](T04_INTERFACES.md). Running it alone in a terminal
waits for protocol input; it is not a browser endpoint. Only the official Python
SDK client is certified by these tests, not every desktop client.

Tokens stay in page memory; reload clears the UI session. SQLite retains sanitized
cases. Record the case ID to reopen it after restart. For ordinary persistent
intake instead of the isolated demo database, use
`.venv/Scripts/python.exe -m flowtrace.api.app` with the same token configuration,
then create a case and import JSON/JSONL/OpenAPI using the
[documented mapping and limits](T02_INTAKE.md). Stop local servers with Ctrl+C.

When scripting subprocesses on Windows, resolve the Python executable to an
absolute path before changing `cwd`. A relative executable path previously
selected the parent environment during T07 verification; that attempt was rejected
and the clean checks were repeated with the correct interpreter.
