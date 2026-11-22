# FlowTrace AI

**Trace it. Understand it. Fix it.**

FlowTrace AI is a local workspace for investigating failed API transactions. Import
JSON/JSONL observations and supported OpenAPI JSON contracts, select a transaction,
and inspect the evidence behind its graph and findings. The Python engine keeps
verified facts, hypotheses and unavailable evidence separate. It needs no LLM or
external AI account.

The workspace includes operation and transaction catalogs, an interactive graph,
findings and an evidence inspector. **Understand It** explains the engine's
observations, expectations, discrepancies and uncertainty at a technical level.
REST and three MCP tools expose the same revisioned cases and evidence. Intake
redacts sensitive fields before SQLite persistence; contract checks report their
supported scope and unavailable evidence.
This is a single-operator loopback preview, with no production connector,
arbitrary URL import, repository scanner, automatic patch or public deployment.

## Install

Tested environment: Windows 11 x64, Python 3.12.6, Node 22.20.0 / npm 10.9.3.
Run from a fresh source directory; installation needs network access.

```powershell
py -3.12 -m venv .venv
.venv/Scripts/python.exe -m pip download --index-url https://pypi.org/simple --require-hashes --only-binary=:all: -r requirements-win-py312.lock --dest artifacts/wheels
.venv/Scripts/python.exe -m pip install --no-index --find-links artifacts/wheels --require-hashes --only-binary=:all: -r requirements-win-py312.lock
.venv/Scripts/python.exe -m pip install --no-deps --no-build-isolation .
.venv/Scripts/python.exe -m pip check
npm.cmd --prefix web ci --no-audit --no-fund
npm.cmd --prefix web run build
```

## Run the dashboard and D01/D02 demo

In the first terminal, generate a private token and start the bundled execution:

```powershell
$env:FLOWTRACE_LOCAL_TOKEN = (.venv/Scripts/python.exe -c 'import secrets; print(secrets.token_urlsafe(32))')
Set-Clipboard -Value $env:FLOWTRACE_LOCAL_TOKEN
.venv/Scripts/python.exe -m flowtrace.demo.run --serve
```

In a second terminal, run `npm.cmd --prefix web run start`. Open
`http://127.0.0.1:3000`, paste the token, select **Use token**, then clear the
clipboard. Open a printed case ID at revision 1 and select its transaction.
Keep ports 8000 and 3000 free before starting; stop servers with Ctrl+C.

- **D01:** the actual Payments request lacks `currency`. Select the required-field
  finding, then **Inspect observation** and **Inspect expectation**. Inventory is
  conditional on payment success, so the engine marks it not applicable.
- **D02:** the corrected bundled mapping executes again: six observations, five
  supported relationships and no violations in the supported checks. The separate
  harness verifies this sandbox integration; imported UI/MCP results remain
  `not_tested / schema_only`, not proof of a production fix.

For persistent user-created cases, run
`.venv/Scripts/python.exe -m flowtrace.api.app` instead of the temporary demo server.
Use the same token configuration, then:

1. Enter a name under **New investigation** and select **Create case**.
2. Open **Import evidence**, choose files and set each **File type**. For contracts,
   supply **Service**, **Environment** and **API version**, then import. Earlier
   revisions remain available; conflicting contracts require an explicit selection.
3. Select a transaction, follow its graph or keyboard-accessible event list, then
   inspect a finding's observation and expectation. **Understand It** summarizes
   the supported conclusions and what the evidence cannot establish.

Imports accept `flowtrace-v1` JSON event arrays or JSONL, OpenAPI 3.0.x/3.1.x
**JSON**, and the documented workflow/HTTP-example JSON formats. The limit is
20 files and 10 MiB total per import. Arbitrary log formats, YAML, archives and
external OpenAPI references are unsupported. See [mapping, schema support and
limits](docs/ARCHITECTURE.md) before importing your own evidence.

## Connect MCP

A compatible stdio client launches the installed interpreter with
`-m flowtrace.mcp.server`, `FLOWTRACE_BACKEND_URL=http://127.0.0.1:8000` and the
same private `FLOWTRACE_LOCAL_TOKEN` as the running backend. Use an absolute
interpreter path and keep credentials out of shared configuration.

The tools are `load_investigation`, `investigate_failure` and `get_evidence`.
They forward to the same local REST backend and database. See
[configuration and examples](docs/DEVELOPMENT.md#mcp). Actual official Python SDK
calls are tested; compatibility with every desktop client is not claimed.

## Developer and reviewer guide

- [Development, verification, demos and troubleshooting](docs/DEVELOPMENT.md)
- [Architecture, data semantics and security boundaries](docs/ARCHITECTURE.md)
- [Scenario oracles and verification gates](docs/DEMO_SCENARIOS.md)
- [Hackathon history, evidence, package and submission status](docs/HACKATHON.md)
- [Third-party notices and unresolved distribution decisions](THIRD_PARTY_NOTICES.md)

Planning and a separate private prototype predated the event; its code and history
were not imported. The [hackathon record](docs/HACKATHON.md) documents the late
baseline capture, AI-assisted development and verification history.
The intended distribution is proprietary; no open-source license or public reuse
grant has been added for original FlowTrace AI code. See the third-party notices
for dependency terms and pending platform decisions. This local checkout does not imply
publication or submission. Do not expose the loopback application with a public tunnel.
