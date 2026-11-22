# Reproduce the packaged FlowTrace preview

This is a local, single-operator application. It needs no external AI account.
Do not expose its local session-token backend to the Internet. Project licensing
and publication remain separate decisions; these commands do not publish it.

## Package identity and prerequisites

The clean-install verification starts from a Git archive of
`cb9c28a64824b330e2a2e1abd60f39e67145221e`, the accepted T08 commit. Its application
and runtime locks are byte-identical to the tested T07 release
`ed232255f09da83f684c8803f4bb862816e4443a`. T09 adds packaging documentation and
evidence; the final delivery manifest identifies the exact delivered commit.

Tested prerequisites: Windows 11 x64, Python 3.12.6, Node 22.20.0, npm 10.9.3,
and Chromium 159.0.8154.6. The Python project requires Python 3.12; the frontend
requires Node 22.20 or later within major version 22. Other platforms are not
certified by this check. Use a new directory extracted from the supplied source
ZIP or the exact approved event commit. Public `main` may still contain only
planning documents: do not assume its latest content is this package.

The source package includes `backend/`, `web/`, `tests/`, synthetic fixtures,
setup scripts, both runtime locks and the evidence/disclosure documents. It does
not include a virtualenv, node_modules, customer data, session token, live SQLite
database or the private pre-event prototype. Keep accompanying presentation media
separate from application installation.

## Install from the extracted source root

Use PowerShell. Confirm the directory has `pyproject.toml`,
`requirements-win-py312.lock` and `web/package-lock.json`, and has no existing
`.venv` or `web/node_modules` to preserve. Do not overwrite another environment.

```powershell
py -3.12 -m venv .venv
.venv/Scripts/python.exe -m pip download --index-url https://pypi.org/simple --require-hashes --only-binary=:all: -r requirements-win-py312.lock --dest artifacts/t09/wheels
.venv/Scripts/python.exe -m pip install --no-index --find-links artifacts/t09/wheels --require-hashes --only-binary=:all: -r requirements-win-py312.lock
.venv/Scripts/python.exe -m pip wheel --no-deps --no-build-isolation --wheel-dir artifacts/t09/project-wheel .
.venv/Scripts/python.exe -m pip install --no-deps artifacts/t09/project-wheel/flowtrace_ai-0.1.0-py3-none-any.whl
.venv/Scripts/python.exe -m pip check
npm.cmd --prefix web ci --no-audit --no-fund
npm.cmd --prefix web run schemas:check
npm.cmd --prefix web run typecheck
npm.cmd --prefix web run test:unit
npm.cmd --prefix web run build
```

The hash lock includes the official MCP SDK and testing dependencies. A plain
project install alone does not recreate that full environment. This procedure
installs a non-editable wheel; reinstall the wheel if application source changes.
Dependency downloads need Internet access. The runtime and synthetic investigation
do not need hosted models or production API access.

If Chromium is not already installed, install the locked Playwright browser:

```powershell
Push-Location web
npx.cmd --no-install playwright install chromium
Pop-Location
```

The browser binary and OS runtimes were preinstalled in the verification host.
Only project environments and dependencies were installed from clean directories;
this is not a clean-OS certification. Standard dependency-download caches may be
used, but hashes and lock versions still apply.

## Run the failing and corrected sandbox

Keep loopback ports 8000 and 3000 free. In the first terminal:

```powershell
$env:FLOWTRACE_LOCAL_TOKEN = (.venv/Scripts/python.exe -c 'import secrets; print(secrets.token_urlsafe(32))')
Set-Clipboard -Value $env:FLOWTRACE_LOCAL_TOKEN
.venv/Scripts/python.exe -m flowtrace.demo.run --serve
```

Keep the token private. In a second terminal, from the same extracted source root:

```powershell
npm.cmd --prefix web run start
```

Open `http://127.0.0.1:3000`, paste the token and select **Use token**. Clear the
clipboard afterward. Open each printed case ID at revision 1, then select its
trace transaction. D01 shows four captured events, a required `/currency`
discrepancy and conditional Inventory **not applicable**. Select the finding and
open **Inspect observation** and **Inspect expectation**. The exact contract
constraint is `/components/schemas/Input/required/2`.

D02 has six observed events and five supported relationships, with zero findings
in the supported checks. The accessible event list opens its actual Inventory
request. The separate run report proves only a controlled synthetic
`passed / integration_flow`. Imported UI/MCP results remain
`not_tested / schema_only`; a valid payload is not proof of a production fix.

For a command-only execution without an operator server:

```powershell
.venv/Scripts/python.exe -m flowtrace.demo.run
```

Read the actual output directory printed by the runner and its
`evidence/run-report.json`. Existing demo directories are not overwritten. Reset
by stopping the owned demo server normally and running it again with a new run
directory; do not delete old evidence or another user's database. For ordinary
persistent case creation/import instead, run
`.venv/Scripts/python.exe -m flowtrace.api.app` with the same private token and
use the workspace's file-import controls. See [mapping and limits](T02_INTAKE.md).

## MCP installation and use

The same hash-locked environment contains official MCP SDK 2.3.0. A compatible
client launches `.venv/Scripts/python.exe -m flowtrace.mcp.server` over stdio,
with these environment variables supplied privately:

- `FLOWTRACE_LOCAL_TOKEN`: the same token used by the running backend.
- `FLOWTRACE_BACKEND_URL`: exactly `http://127.0.0.1:8000`.

Use the absolute interpreter path in client configuration when its working
directory differs. Do not put the token in an argument, URL, committed config or
screenshot. Stdio is not a browser endpoint; starting it alone waits for a client.
Exactly three tools are available: `load_investigation`, `investigate_failure`
and `get_evidence`. For a small allowlisted example,
`load_investigation` accepts `{"request":{"bundle_id":"foundation-demo"}}`.
Use returned case/revision/selector/evidence identifiers for subsequent calls.
See [complete tested tool configuration](T04_INTERFACES.md).

The official Python SDK client was actually executed. Other desktop MCP clients
were not certified; no universal compatibility is claimed. The adapter forwards
to the same engine and persistence owner as REST, without a separate SQLite writer.

## Package verification commands

Run the browser suites one at a time. They refuse to replace an existing server,
start production Next plus disposable Uvicorn/SQLite, and generate private tokens.

```powershell
.venv/Scripts/python.exe -m pytest -q --junitxml=artifacts/t09/pytest.xml
npm.cmd --prefix web run test:e2e
npm.cmd --prefix web run test:e2e -- --config=playwright.t06.config.ts
.venv/Scripts/python.exe -m flowtrace.demo.run --run-id t09-package
```

Use a new run ID if `t09-package` already exists. Pytest includes actual MCP
subprocess discovery/tool calls, REST parity, authentication/isolation failures,
restart/rollback and executed D01/D02. The ordinary browser suite exercises file
import, findings, exact evidence, keyboard navigation, unknown/error/stale states
and hostile text. The separate T06 browser suite executes fresh services and
inspects those new cases. No successful API response is simulated.

## Troubleshooting

| Symptom | Action |
|---|---|
| Missing Python/Node or unsupported version | Install the prerequisites above; check `py -3.12 --version` and `node --version` before creating the new environment. |
| Locked dependency download fails | Check connectivity to the explicit registry, preserve the error, and retry the same hash-locked command. Do not remove hashes or substitute versions. |
| Port already occupied | Stop only your known FlowTrace process or choose another time. The fixed MCP/backend origin cannot be changed arbitrarily. |
| Browser 403 or MCP forbidden | Supply the same backend token; do not regenerate a different one for the client. Use the exact loopback origin. Reloading the page clears its memory-only token. |
| Backend unavailable | Confirm the backend is running before starting MCP. Keep stdout reserved for MCP protocol; inspect sanitized stderr locally. |
| Stale revision/selection | Reload the current case revision and select its transaction again. Do not reuse IDs from another case. |
| Unsupported/unsafe import | Follow the JSON/JSONL mapping and JSON OpenAPI support profile. YAML, archives, external references and arbitrary URL fetching are not supported. |
| Repeated sandbox run ID | Use a new run ID. Preserve the existing execution rather than overwriting it. |
| Windows subprocess uses the wrong environment | Resolve the new `.venv/Scripts/python.exe` to an absolute path before changing a subprocess working directory. |

Raw local installation logs may contain operator paths. Keep them outside the
public package; the portable verification record carries sanitized commands,
counts, timestamps and hashes. The full [T07 release limits](T07_RELEASE_READINESS.md)
and [T08 recording disclosures](T08_DEMO_READINESS.md) remain applicable.

## Actual clean-package results

**PASS.** Executed on November 21, 2026, from
`23:31:09.701545-06:00` through `23:35:52.324413-06:00`, America/Costa_Rica.
The local verified archive is `artifacts/t09/reproduction/source-cb9c28a.zip`;
the fresh installation is `artifacts/t09/reproduction/clean/`. It started with
169 archived files and no `.git`, `.venv` or `web/node_modules`. All 169 original
file hashes still matched after the checks; all 86 T07 verification hashes
matched before and after installation.

| Executed check | Actual result |
|---|---|
| New Python environment and hash-required PyPI download | PASS; 48 locked wheels downloaded, no copied virtualenv |
| Offline hash-required install, project wheel build/install, pip check | PASS; non-editable wheel, 28 installed Python sources match archive |
| `npm.cmd --prefix web ci --no-audit --no-fund` | PASS; 95 packages installed into new node_modules |
| Canonical schema check and TypeScript | PASS |
| Frontend units | 8 passed; zero failures/skips |
| Production Next build | PASS; command elapsed 22.809 seconds |
| Full Pytest suite | 299 passed in 55.21 seconds; zero failures/errors/skips |
| Ordinary real Chromium suite | 22 passed in 51.783 seconds; zero skipped/unexpected/flaky |
| Freshly executed D01/D02 Chromium suite | 2 passed in 10.056 seconds; zero skipped/unexpected/flaky |
| Standalone `--run-id t09-package` | PASS; actual failure/correction executed and imported, assertions exit 0 |

All 16 recorded commands exited 0. The browser durations above come from actual
Playwright result JSON; whole command durations include startup/cleanup overhead.
Pytest includes real official SDK 2.3.0 subprocess discovery and all three tools.
Executed D01/D02 MCP evidence counts were 21/28, with REST parity and protocol
`2026-07-28`. D01's expected integration failure remains `failed`; D02 is
`passed`, both only at `integration_flow` scope. Their observed graphs contain
4 nodes/3 links and 6 nodes/5 links respectively. D02 has zero findings. Five
new genuine browser screenshots and actual execution records were retained.

Portable command/source/artifact details are in
`artifacts/t09/reproduction/verification.json`, incorporated into the final T09
evidence record. Raw logs remain local. No installation failure, dependency
substitution, app edit or manual workaround was needed. Existing global OS/browser
runtimes and package-manager caches were available; no existing project environment
or installed application was reused.

The T07 performance benchmark was not repeated in T09; its measured results
remain dated T07 evidence. Other OS/browser/desktop-client checks, hosted access
and a human spoken presentation remain NOT RUN. These limits do not change the
successful local clean-package installation and executed investigation checks.
