# T06 executed integration demo

The developer harness executes three bundled FastAPI services through real HTTP
requests over in-process ASGI transports. It captures the serialized requests,
actual response bodies/statuses and Content-Type headers. It then creates two
independent cases using ordinary authenticated REST intake. The Investigation
Engine, REST implementation, MCP adapter, SQLite semantics and UI application
code are unchanged.

This is a controlled synthetic sandbox correction. It is not a production fix,
an arbitrary API executor or proof that imported logs are authentic. The harness
never loads `oracle.json` or saved observations to produce execution evidence.

## Execute locally

Use the existing competitive worktree on `codex/event-20261120`. From its root,
with the existing Windows/Python 3.12 environment and hash lock installed:

```powershell
.\.venv\Scripts\python.exe -m flowtrace.demo.run
```

The default run name uses the actual local clock. An optional `--run-id` accepts
only lowercase letters, digits and hyphens. An existing run directory is rejected
without overwriting it. Each invocation creates an isolated database and artifacts
under ignored `artifacts/t06/<run-id>/`. It does not write to the operator database.
Exit 0 means both expected scenario behaviors and their investigation assertions
passed; D01's integration outcome is still **failed**. Any failed assertion or
handled execution/import error produces a failed report and nonzero exit status.

Artifacts under `<run-id>/evidence/`:

- `run-report.json`: actual execution times, per-run assertions, input and Python
  source digests, reset snapshots, case/revision/trace identities, verification
  scope, exit status and limitations.
- `D01/` and `D02/`: captured JSONL/JSON events, declared OpenAPI contracts,
  workflow and import manifest; `execution.json` preserves serialized HTTP
  request/response bodies and hashes; `investigation.json` contains actual REST
  analysis, evidence, import counts and original/sanitized source hashes.
- The pair report hashes these artifacts. It is an unsigned local record, not a
  credential: anyone who edits a local file can fabricate a claim. Re-execute the
  reviewed harness to establish trust. The product never accepts this report as
  verification authority.

`httpx2==2.16.2`, already present in the tested hash lock, is now a direct pinned
dependency for ASGI transport. No package version or lock hash changed. The
installed ASGI transport implementation was inspected against the documented
[ASGI transport interface](https://www.python-httpx.org/advanced/transports/).
There is no socket fallback, proxy, redirect, arbitrary destination or external
credential in the service harness. Only the three fixed bundled endpoints can be
called. The services have no lifespan/startup dependencies.

## Open the executed cases in the existing workspace

Set `FLOWTRACE_LOCAL_TOKEN` privately in your terminal to a strong local session
token of at least 32 characters, following [the existing local setup](T04_INTERFACES.md).
Do not save it in Git, a URL or an execution report. Then run:

```powershell
.\.venv\Scripts\python.exe -m flowtrace.demo.run --serve
```

This checks that port 8000 is free, executes a fresh pair, prints the case IDs and
serves only that run's isolated case database on `127.0.0.1:8000`. It exposes the
existing investigation API, not the three demo services or an execution route.
In another terminal use the [T05 workspace setup](T05_WORKSPACE.md) and
`npm.cmd --prefix web run start`. Enter the token in the UI, open a printed case
at revision 1 and select its `trace_id` transaction.

For D01, select `REQ_REQUIRED_FIELD`, then **Inspect observation** and **Inspect
expectation**. The required-property locator is
`/components/schemas/Input/required/2`; the missing instance pointer is
`/currency`. The workflow's `reserve` step is **not applicable**. For D02, inspect
the six-event graph and select Inventory's actual request through the keyboard
event list. The declaration uses `POST /reservations`.

Keep the separate `run-report.json` open beside the UI. Its corrected-run
`passed / integration_flow` result comes from actual service assertions. The UI
correctly retains `not_tested / schema_only` because imported observations alone
cannot verify a code correction. Changing only the input JSON while retaining
the defective mapping still fails. A report uploaded as `verification_report`
is rejected; a verification field disguised as an event is rejected as a record
and cannot promote any finding. There is no run-import or execution endpoint.

The existing MCP configuration can inspect these same served cases using
`load_investigation`, `investigate_failure` and `get_evidence`; use the printed
case ID, revision 1 and its trace selector. No new MCP tool was added.

## What the two executions establish

Both send exactly this Orders request:

```json
{"order_id":"o-17","amount":1250,"currency":"CRC","sku":"SKU-DEMO-1","quantity":1}
```

| Actual exchange | D01 defective mapping | D02 corrected mapping |
|---|---|---|
| Orders to Payments | `{"order_id":"o-17","amount":1250}` | Same fields plus `"currency":"CRC"` |
| Payments response | 422, `MISSING_CURRENCY` | 201, `payment-1`, `authorized` |
| Inventory request | No invocation captured or recorded by the isolated harness | `{"order_id":"o-17","sku":"SKU-DEMO-1","quantity":1}` |
| Inventory response | None | 201, `reservation-1`, `reserved` |
| Orders response | 502, `PAYMENT_REJECTED`, `failed` | 201, `confirmed` |
| Inventory state | Stock remains 10; zero reservations | Stock becomes 9; one reservation |
| Imported analysis | One missing-currency contract violation plus two observed HTTP failures | Zero findings; no violations detected in supported checks |
| Observed graph | Four nodes, three confirmed links | Six nodes, five confirmed links |

Both downstream request parents are Orders. Payment success is a declared
workflow condition for Inventory, not evidence of a Payments-to-Inventory call.
Every node resolves to a captured source record; every contract finding cites
observation and expectation. The engine does not infer the code mapping defect
from service names. The reviewed harness code and local execution report identify
the controlled switch.

Each scenario resets stock and transaction records. Run/trace IDs differ; the
same run identifier reproduces logical captures. Case IDs and actual execution
timestamps are intentionally new. Revision identity is the pair `(case ID, 1)`,
not a global revision number. Logical event timestamps start at
`2026-11-20T15:00:00Z` and advance by 10 ms; they are explicitly synthetic and
never represented as the actual execution date. Actual timestamps use
America/Costa_Rica and appear separately in every report.

## Verification and limits

See [the T06 verification record](T06_VERIFICATION.md) for exact executed commands,
counts, failure history, evidence references and screenshot locations. The tests
cover attempted network denial, fixed destinations, state reset, identical reruns,
renamed run identifiers, wire hashes, exact graph provenance/relationships, real
REST import, restart, cross-case isolation, forged reports, failure reporting,
actual official SDK parity and real Chromium journeys. No successful API response
is mocked in the browser or MCP checks.

Only the canonical synthetic checkout input and mapping switch are demonstrated;
this is not a general commerce implementation. State is in-memory inside each
service run; the investigation database persists the captured evidence. The
verification artifact has no signature or external attestation. SDK compatibility
is tested with the official Python client; no desktop-client compatibility is
claimed. Chromium on Windows is the exercised browser. Existing body-schema,
uncertainty and source-authenticity limits remain. T07 performance/fresh-install
release gates, P1 and production verification are outside T06.

Pre-event T01 work and prior design knowledge remain disclosed. No private
prototype, original repository, backup or history was accessed or imported.
Main is unchanged. No push, merge, deployment, publication or submission occurs.
