# ![FlowTrace AI. Trace it. Understand it. Fix it.](docs/assets/flowtrace-banner-1600x640.png)

**FlowTrace AI** helps you investigate failed API transactions on your own machine.
Import captured requests and responses, follow a call across services, and compare
the payload with its OpenAPI contract. The visual workspace and three MCP tools
share one deterministic Python engine. You can run the entire demo without an AI account.

**[Demo Video (2:55)](https://youtu.be/ds5OvxnoyTk)** · [Download MP4](https://github.com/MiguelAngelAI/flowtrace-ai-dojo-2026/releases/download/v0.1.0/flowtrace-ai-demo-1080p.mp4) · [Run locally](#quickstart) · [Connect MCP](#mcp) · [Explore the architecture](docs/ARCHITECTURE.md)

## Why did checkout return 502?

In the bundled demo, Orders calls Payments without `currency`. Payments returns
`422` and Orders returns `502`. Select the required-field finding. **Understand It**
shows the missing field and links to the rule in the contract.

![Four observed events in Orders and Payments. The selected finding links /currency to the required field in the Payments contract.](docs/assets/d01-understand.png)

| Failed checkout (D01) | Corrected checkout (D02) |
| --- | --- |
| [![Evidence inspector showing currency in the OpenAPI required list](docs/assets/d01-contract.png)](docs/assets/d01-contract.png) | [![Six observed events across Orders, Payments and Inventory](docs/assets/d02-graph.png)](docs/assets/d02-graph.png) |
| Inventory requires successful payment. Its step is **not applicable**. | The demo forwards `currency` and runs again. This time the trace includes Inventory. |

The demo harness checks both executions in a synthetic sandbox. The workspace
only evaluates the evidence you import. A clean schema check cannot establish
that a production fix works.

## What you can investigate

- Follow confirmed calls and inferred associations in the graph or keyboard-accessible event list. A shared trace ID alone cannot prove which service called another.
- Compare an observation with a contract rule down to the JSON pointer. Inspect source hashes and see where missing data or conflicting contracts limit the result.
- Reopen an earlier case revision to review its evidence and contract selections after a new import.

## Quickstart

Use two PowerShell terminals on Windows 11 x64. The tested setup uses Python
3.12.6, Node.js 22.20.0 and npm 10.9.3. Installation needs network access.
Keep ports 3000 and 8000 free.

### 1. Install and start the workspace

In **terminal 1**, clone the repository and build the frontend. If you already
have a checkout, start at the repository root with the `py` command.

```powershell
git clone https://github.com/MiguelAngelAI/flowtrace-ai-dojo-2026.git
Set-Location flowtrace-ai-dojo-2026
py -3.12 -m venv .venv
.venv/Scripts/python.exe -m pip download --index-url https://pypi.org/simple --require-hashes --only-binary=:all: -r requirements-win-py312.lock --dest artifacts/wheels
.venv/Scripts/python.exe -m pip install --no-index --find-links artifacts/wheels --require-hashes --only-binary=:all: -r requirements-win-py312.lock
.venv/Scripts/python.exe -m pip install --no-deps --no-build-isolation .
.venv/Scripts/python.exe -m pip check
npm.cmd --prefix web ci --no-audit --no-fund
npm.cmd --prefix web run build
npm.cmd --prefix web run start
```

Open [the workspace](http://127.0.0.1:3000). Leave terminal 1 running.

### 2. Set your local session token

In **terminal 2**, open the same repository folder. Run both lines together.
They create a random token for this shell and copy it to your clipboard without printing it.

```powershell
$env:FLOWTRACE_LOCAL_TOKEN = (.venv/Scripts/python.exe -c 'import secrets; print(secrets.token_urlsafe(32))')
Set-Clipboard -Value $env:FLOWTRACE_LOCAL_TOKEN
```

**Before copying anything else**, paste into **Local session token** and select
**Use token**. The browser holds it in memory until you reload or clear the
session. Opening a case will authenticate the request. If you missed the paste,
rerun just the `Set-Clipboard` line in terminal 2.

### 3. Run the two cases

Back in **terminal 2**, launch the demo backend. Copying this command replaces
the token on your clipboard. Clear clipboard history if enabled.

```powershell
.venv/Scripts/python.exe -m flowtrace.demo.run --serve
```

Wait for `T06 assertions: PASS`. Each run prints fresh D01 and D02 case IDs.

1. Expand **Investigations → Open an existing case**. Paste the D01 **case ID** (the 32 characters after `case`), enter revision `1` and select **Open case**.
2. Under **Transactions**, select the trace. In **Findings**, choose `REQ_REQUIRED_FIELD`. Use **Inspect observation** and **Inspect expectation** to compare the request with the contract.
3. Reopen **Investigations** and repeat with D02. Select its trace to see six events and five confirmed relationships.

Stop each server with **Ctrl+C**. For a lost token, a port conflict or your own
evidence, see [the local setup guide](docs/DEVELOPMENT.md#local-sessions-and-saved-cases).

## MCP

A Model Context Protocol (MCP) client can inspect the same case and revision
through the local stdio adapter. Use `load_investigation` to find a transaction,
`investigate_failure` to retrieve its graph and findings, and `get_evidence` to
read the cited excerpts. [Configure the client and try a request](docs/DEVELOPMENT.md#mcp).

## Architecture and tests

FastAPI redacts imports before storing immutable revisions in SQLite. The
[Python engine](backend/flowtrace/domain/) reconstructs transactions and evaluates
contracts and workflows. Both the [Next.js workspace](web/) and the
[MCP adapter](backend/flowtrace/mcp/) consume the same REST results.

After installation, stop the demo and run `.venv/Scripts/python.exe -m pytest -q`
for backend and real MCP stdio tests. The [verification guide](docs/DEVELOPMENT.md#verification)
covers schema parity, TypeScript, the production build and Playwright.
See [demo scenarios](docs/DEMO_SCENARIOS.md) for expected results and negative controls.

## Limits

This is a single-user, loopback-only tool. Use sanitized data. Imports accept
`flowtrace-v1` JSON arrays or JSONL and a [subset of OpenAPI 3.0/3.1 JSON](docs/ARCHITECTURE.md#supported-openapi-body-profile).
Each import allows up to 20 files and 10 MiB total. There is no live traffic
collection, external reference fetching, automatic patching or hosted service.

## Background and licensing

FlowTrace AI began as a Dojo AI Hackathon 2026 project. Planning and a separate
private prototype predated the event. The event implementation started from a
[clean baseline](PUBLIC_BASELINE.md) without that prototype's code or history.
Codex assisted development, tests and presentation. The [event record](docs/HACKATHON.md)
preserves the timeline, disclosure and [screenshot provenance](docs/evidence/T08_VERIFICATION.json).

The original code is proprietary. No open-source license has been granted.
See [third-party notices](THIRD_PARTY_NOTICES.md) for dependency and media terms.
