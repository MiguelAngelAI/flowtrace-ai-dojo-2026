# FlowTrace AI

**Trace it. Understand it. Fix it.**

FlowTrace is a local investigation workspace for developers and IT analysts.
Import JSON/JSONL observations and supported OpenAPI JSON contracts, select a
transaction, follow its observed graph, and inspect the exact evidence behind a
finding. Understand It separates what happened, what was expected and what the
available evidence can establish.

This checkout contains the competitive P0 implementation. Public GitHub main
was still the planning baseline at the T09 read-only check; this local package
does not establish that implementation has been published or submitted.
The working name is temporary. No public software license has been selected.

## Run the local demonstration

Tested on Windows 11 x64, Python 3.12.6 and Node 22.20.0 / npm 10.9.3.
Use a fresh extracted source directory. Dependencies are pinned. Installation
needs network access; the engine and workspace need no external AI account.

```powershell
py -3.12 -m venv .venv
.venv/Scripts/python.exe -m pip download --index-url https://pypi.org/simple --require-hashes --only-binary=:all: -r requirements-win-py312.lock --dest artifacts/wheels
.venv/Scripts/python.exe -m pip install --no-index --find-links artifacts/wheels --require-hashes --only-binary=:all: -r requirements-win-py312.lock
.venv/Scripts/python.exe -m pip install --no-deps --no-build-isolation .
.venv/Scripts/python.exe -m pip check
npm.cmd --prefix web ci --no-audit --no-fund
npm.cmd --prefix web run build
```

In the first terminal, create a private token and start the bundled failing and
corrected demo. This copies the token without printing it:

```powershell
$env:FLOWTRACE_LOCAL_TOKEN = (.venv/Scripts/python.exe -c 'import secrets; print(secrets.token_urlsafe(32))')
Set-Clipboard -Value $env:FLOWTRACE_LOCAL_TOKEN
.venv/Scripts/python.exe -m flowtrace.demo.run --serve
```

In a second terminal in the same directory:

```powershell
npm.cmd --prefix web run start
```

Open `http://127.0.0.1:3000`, paste the token, select **Use token**, and clear the
clipboard. Open a printed case ID at revision 1 and select its transaction.
Keep ports 8000 and 3000 free before startup; stop servers with Ctrl+C.

- **D01:** Payments receives a request without `currency`. Select the required-field
  finding; open **Inspect observation** and **Inspect expectation**. Inventory is
  conditional on successful payment and is **not applicable**.
- **D02:** corrected bundled code actually executes. Six observed events and five
  supported relationships reconstruct the successful sandbox flow.
- The separate harness report supports `passed / integration_flow` only for that
  sandbox. Imported UI/MCP results remain `not_tested / schema_only`.

For persistent user-created cases, start
`.venv/Scripts/python.exe -m flowtrace.api.app` with the same token configuration
instead of the temporary demo server. Create a case in the UI and follow the
[documented input mapping and limits](docs/T02_INTAKE.md).

## What is implemented

- Bounded JSON/JSONL and supported OpenAPI 3.0/3.1 JSON intake, redaction before
  SQLite persistence, immutable revisions and source hashes.
- Operation and transaction catalogs; conservative correlation, request/response
  pairing and explicit uncertainty when identifiers or expectations conflict.
- Interactive React Flow graph, keyboard event list, findings and exact source /
  contract evidence inspector.
- Deterministic Technical-level Understand It; no LLM correctness dependency.
- Shared REST API and exactly three MCP stdio tools:
  `load_investigation`, `investigate_failure`, `get_evidence`.
- Bundled Orders/Payments/Inventory execution harness with failing/corrected
  synthetic runs and separate verification assertions.

There is no hosted multi-user service, production connector, arbitrary URL import,
automatic patch, user-facing HTTP executor or repository scanner. Unsupported
constraints and missing evidence remain visible; absence of findings is not a
universal system-health verdict.

## MCP installation and use

The Python installation above includes the pinned official SDK. A compatible
stdio client launches `.venv/Scripts/python.exe -m flowtrace.mcp.server` with
`FLOWTRACE_BACKEND_URL=http://127.0.0.1:8000` and the same private
`FLOWTRACE_LOCAL_TOKEN` as the running backend. Use an absolute interpreter path
when configuring a client, and keep the token outside shared configuration.

The adapter forwards to the fixed local REST backend; it is not a remote MCP
endpoint or a separate database. See [tool schemas, examples and configuration](docs/T04_INTERFACES.md).
Real Python SDK calls are tested; universal desktop-client compatibility is not claimed.

## Verification and reviewer guide

- [T09 installation results and troubleshooting](docs/T09_REPRODUCTION.md)
- [T07 release/security/performance evidence](docs/T07_RELEASE_READINESS.md)
- [T08 recording, exact revision, script and pitch](docs/T08_DEMO_READINESS.md)
- [T09 package, inventory and remaining actions](docs/T09_SUBMISSION_READINESS.md)
- [Submission text and actual form-field evidence](docs/T09_SUBMISSION_DRAFT.md)
- [License and third-party review](docs/T09_LICENSE_REVIEW.md)

Run backend tests with `.venv/Scripts/python.exe -m pytest -q`. Frontend checks
are `npm.cmd --prefix web run schemas:check`, `typecheck`, `test:unit`, `build`
and `test:e2e`. The separate executed-flow browser suite uses
`npm.cmd --prefix web run test:e2e -- --config=playwright.t06.config.ts`.
Install Chromium with `npx.cmd --no-install playwright install chromium` from
`web/` if absent. Tests use synthetic data and disposable storage.
Exact commands/counts are recorded in the reports; these instructions alone
are not a passing-test claim.

## Safety, scope and disclosure

This is a single-operator loopback application. Tokens remain in UI memory.
Host/Origin guards and upload limits protect the tested local workflow; they do
not establish Internet-facing authentication, tenancy or production security.
Do not expose it with a public tunnel. See the
[deployment and publication assessment](docs/T09_PUBLICATION_PLAN.md).

Planning and a separate private prototype were developed before the event.
They remain disclosed; private prototype code/history were not imported into
this implementation. The actual event baseline was captured late on November 20,
2026, and is marked **LATE_CAPTURE**, without backdating. See
[PUBLIC_BASELINE.md](PUBLIC_BASELINE.md), the
[event baseline](docs/EVENT_BASELINE_20261120.md) and
[HACKATHON_PROGRESS.md](HACKATHON_PROGRESS.md) for the dated record.
Codex assisted planning, implementation, review, tests and presentation
preparation; executed assertions support the claims, not generated prose alone.

Original project code currently has no chosen public license. Third-party terms
remain applicable; [notices](THIRD_PARTY_NOTICES.md) do not grant a license to
FlowTrace. Source publication, media hosting, deployment and submission require
separate explicit approval.
