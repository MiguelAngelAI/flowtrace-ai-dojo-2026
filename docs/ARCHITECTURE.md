# Architecture and Decision Record

**T05 event update, 2026-11-21:** the standalone Next.js workspace consumes the shared REST engine with import, transaction graph, findings, exact evidence and Understand It. See [setup, real browser verification and limitations](T05_WORKSPACE.md). Main remains unchanged. T06 has not started; older notices below are historical snapshots.

**T04 event update:** shared REST and exactly three official-SDK stdio tools are implemented and tested against a fixed authenticated local backend. See [configuration, verification and limitations](T04_INTERFACES.md). T05 has not started; main remains unchanged. Earlier notices below are dated snapshots.

**T03 event update:** the shared `TransactionService` performs read-only analysis over immutable T02 revisions, with typed graph/findings and no new REST/MCP routes. Analysis caching/persistence is deferred; deterministic recomputation preserves historical input semantics. See [implemented boundaries](T03_TRANSACTIONS.md) and [verification](T03_VERIFICATION.md).

**T02 event update:** persisted intake and local REST guards are implemented on the competitive branch. SQLite uses bounded immutable JSON revision snapshots rather than prematurely split domain tables; see [implemented protocol and storage decision](T02_INTAKE.md) and [actual verification](T02_VERIFICATION.md). T03 analysis and product MCP/UI remain unimplemented.

**T01 dependency decision, 2026-11-20:** the tested foundation pins Python 3.12.6, Pydantic 2.14.4, both OpenAPI validators 0.9.0 and official MCP 2.3.0. The exact Windows dependency graph has a hashed lock. Next.js 16.4.6 / React 19.3.1 / React DOM 19.3.1 are selected by Node/peer compatibility; actual UI build verification remains T05. See [dependency selection and tests](T01_FOUNDATION_RECORD.md). No REST server, persistence or product MCP adapter is implemented by T01.

Status: planned architecture, originally 2026-11-15; T00.5 clarifications dated 2026-11-16. No components are included on main. Separate pre-event T01 work is disclosed in [HACKATHON_PROGRESS.md](../HACKATHON_PROGRESS.md). Decisions below are defaults for execution, not invitations to redesign the stack during every task.

## A local modular monolith

Use one Python Investigation Engine behind a FastAPI application. A Next.js client is the independent workspace. A small official-SDK MCP stdio adapter calls the same local REST API. Only the backend owns SQLite and business logic. This adds a local HTTP hop for MCP, but avoids two writers, divergent engines, and duplicate authorization rules.

```mermaid
flowchart LR
    Files[Authorized evidence files] --> API[FastAPI REST adapter]
    Web[Next.js visual workspace] --> API
    AI[Compatible AI client] --> MCP[Official SDK stdio adapter]
    MCP --> API
    API --> Engine[Investigation Engine]
    Engine --> Intake[Normalize and redact]
    Engine --> Correlate[Correlate observed events]
    Engine --> Validate[Validate selected contracts]
    Engine --> Diagnose[Findings and graph projections]
    Engine --> DB[(SQLite and sanitized artifacts)]
    Harness[Local synthetic test harness] --> Files
```

P0 runtime: loopback backend, loopback web development server, and an MCP subprocess launched by the AI client when used. The optional demo harness is a separate local process/test runner, not another production service. There are three domain services in the demonstration, but they may run as three FastAPI subapplications in one process. They exchange real request/response data through an ASGI test transport. This demonstrates integration semantics, not distributed infrastructure reliability.

## Stack decisions

| Technology | Decision and justification |
|---|---|
| Python | Keep. Default Python 3.12; confirm installed runtime in T01. One backend language for parsing, validation, tests, and MCP contracts. |
| FastAPI / Pydantic | Keep. Pydantic v2 models define our input/output envelopes and generate schemas; strict payload validation must not coerce an invalid incoming body into validity. |
| Official Python MCP SDK | Keep. Pin a tested release and its dependency lock in T01; follow that major version's documentation. Do not copy APIs from a different major version or substitute a third-party similarly named SDK. |
| Next.js / TypeScript | Keep. One client application, no server-side investigation logic or database access. Default Node 22 and an exact compatible stable Next.js/React pair selected in T01. No server actions are required. |
| Tailwind / shadcn/ui | Keep Tailwind; use only a few needed shadcn components if setup is quick. Native controls are an acceptable fallback. No design-system project. |
| React Flow | Keep for selectable actual-event graphs. Use the official `@xyflow/react` package and a simple deterministic service-column layout; no graph database or layout service. |
| OpenAPI libraries | Use `openapi-spec-validator` for document structure and `openapi-schema-validator` for version-aware payload schemas. Own the small operation matcher and coverage bookkeeping. Defer `openapi-core` until full HTTP serialization semantics justify its adapter cost. |
| SQLite | Keep via standard library `sqlite3`; single writer, foreign keys, explicit transactions, schema version table. No ORM, Redis, queue, or separate database server. |
| Pytest / Playwright | Keep. Backend deterministic tests and one Chromium end-to-end suite. Tests run in temporary data directories and without internet. |

The [official SDK installation guide](https://py.sdk.modelcontextprotocol.io/get-started/installation/) currently documents v2 and warns about migration from v1. T01 must select and record an exact version after a real client smoke test; “latest” is not a reproducible dependency. The [Next.js installation guide](https://nextjs.org/docs/app/getting-started/installation) lists platform/runtime prerequisites. This blueprint does not claim those versions were installed or tested.

The two validation libraries distinguish [specification validation](https://openapi-spec-validator.readthedocs.io/en/latest/) from [schema validation](https://openapi-schema-validator.readthedocs.io/en/latest/). `openapi-core` supports [request/response validation](https://python-openapi.org/openapi-core/docs/latest/validation/), but that broader support is not automatically a FlowTrace feature. React Flow provides the [interactive graph foundation](https://reactflow.dev/learn); all investigation semantics stay in Python.

## Proposed package boundaries

Future layout, not directories created in T00:

```text
backend/flowtrace/domain/        canonical models and pure rules
backend/flowtrace/application/   import, analyze, evidence, and case services
backend/flowtrace/adapters/      JSON/JSONL, OpenAPI, SQLite, future AST scanner
backend/flowtrace/api/           FastAPI routes and local access guards
backend/flowtrace/mcp/           SDK schemas and REST forwarding only
web/                            Next.js client and presentation mapping
demo/                           three synthetic services and repeatable runner
tests/                          fixtures, unit, integration, MCP, security
web/e2e/                        Playwright journeys
artifacts/                      ignored local outputs and run records
```

Domain code must not import FastAPI, SDK objects, React concepts, filesystem globals, or an LLM provider. Repository and file access live in adapters. Application functions return versioned DTOs. Generate or check TypeScript DTOs against backend JSON Schema; do not maintain a competing frontend definition of a finding.

## Data flow and persistence

1. Create a case and upload bounded files, each with a declared type and source service/environment when known. Upload filenames are display labels, never storage paths.
2. Compute a digest of input bytes in memory, parse, redact designated sensitive fields, and persist only sanitized evidence. Discard original bytes after the import. A digest proves byte identity, not authenticity or completeness.
3. Validate the contract document with all external reference resolution disabled. Produce operation records and explicit support coverage. Invalid contracts remain intake errors and cannot be used for diagnosis.
4. Commit evidence, normalized events, contracts, and the new case revision atomically. Partial JSONL success requires user-visible rejected-record counts. A failed database write exposes no half-imported revision.
5. Analyze a selected transaction against the selected contract/workflow revisions. Store immutable results keyed by case revision, selector, engine/rule version, and redaction policy version. Repeating an identical request returns the same semantic result.
6. Expose graph, findings, coverage, unknowns, and evidence through REST/MCP. Subsequent imports create a new revision; old findings keep their original evidence and remain inspectable.

Minimal tables: `investigations`, `sources`, `evidence`, `events`, `contracts`, `workflows`, `analyses`, `schema_version`. IDs are case-scoped or composite-key constrained; no lookup by bare evidence ID across cases. Store bounded JSON fields rather than prematurely normalizing every nested attribute. Index case/revision plus trace and request keys. Use a short busy timeout and a single analysis/import lock; return a retriable busy error instead of silently losing writes. P0 harness verification records are separate local test artifacts linked to imported case/revision IDs; no public route can assert a trusted passed run. Add a `verification_runs` table only with a separately gated trusted executor.

No background worker in P0. Synchronous requests are bounded to the published input limits. Deleting a case removes its stored sanitized evidence and analyses through one local explicit action; original user files are never removed. Do not promise forensic secure erasure from SQLite or operating-system backups.

## REST contract v1

Every success/error envelope carries `schema_version`, `request_id`, and applicable `investigation_id`/`revision`. A result carries `coverage`, `warnings`, and `truncated` where appropriate. Pagination uses revision-bound opaque cursors, default 50/max 200 records; invalidated cursors fail explicitly. IDs are opaque strings, not file paths.

| Route | Request | Result |
|---|---|---|
| `POST /api/v1/investigations` | name, optional description | New case ID, revision 0 |
| `POST /api/v1/investigations/{id}/imports` | multipart files + JSON manifest with file types and service bindings | New revision, accepted/rejected counts, source IDs and diagnostics |
| `POST /api/v1/bundles/{bundle_id}/load` | no paths; server-configured sanitized demo bundle ID | Idempotently loaded case/revision; the MCP load operation maps here |
| `GET /api/v1/investigations/{id}` | optional revision | Metadata, source inventory, coverage summary |
| `GET /api/v1/investigations/{id}/transactions` | revision, cursor | Selectable transaction keys, ambiguous/unassigned counts |
| `GET /api/v1/investigations/{id}/operations` | revision, cursor | Contract-derived operations with provenance |
| `POST /api/v1/investigations/{id}/analyses` | revision, transaction selector | AnalysisResult: graph, findings, unknowns, technical explanation |
| `GET /api/v1/investigations/{id}/evidence` | revision, evidence IDs (max 50) | Sanitized excerpts, locators, redactions, digests |
| `DELETE /api/v1/investigations/{id}` | local explicit action | Removal confirmation |

Analysis graph maximum: 200 observed events. Exceeding it returns `LIMIT_EXCEEDED` and asks for a narrower selector; do not show an apparently complete truncated graph. Paginated transaction catalogs can contain more events. Default errors: `INVALID_INPUT` (400), `FORBIDDEN` (403), `NOT_FOUND` (404), `REVISION_CONFLICT`/`BUSY` (409), `LIMIT_EXCEEDED` (413), `UNSUPPORTED_FORMAT` (415), `INVALID_CONTRACT` (422), `INTERNAL_ERROR` (500). Invalid individual records appear as structured import diagnostics. Missing evidence for analysis is a successful `insufficient_evidence` outcome, not a server crash. Internal errors return sanitized messages plus a local request ID.

## Minimal MCP contract

### T00.5 clarification: selecting expectations without a new endpoint

The existing import route accepts a manifest with required `base_revision` and optional `contract_selections`. Each selection names `(service, environment, api_version)` and exactly one contract reference: an existing same-case `source_id` or an `upload_id` in this request. A selection-only request has an empty file list. The application resolves upload IDs to source IDs before atomically committing the next revision. Return 409 on a stale base revision and 422 for invalid, unbound or cross-case selections; preserve the previous revision on failure. Omitted selections retain existing choices. If an operation has one applicable contract, record that automatic selection in the revision; conflicting candidates without a selection remain unresolved. Repeating an identical import/selection is idempotent. Analysis always references the resulting immutable selection snapshot, never the latest mutable contract. This specifies the already-planned contract-binding behavior; it is not implemented in T00.5.

### P0 tools

Exactly three P0 tools. SDK-generated input/output schemas are tested over a real stdio transport. Domain errors return a consistent tool error envelope; insufficient evidence is normal structured output. Client/library field spelling follows the pinned SDK, not guessed casing.

| Tool | Input | Output and behavior |
|---|---|---|
| `load_investigation` | Exactly one of `bundle_id` or `investigation_id`; optional revision for existing case | Case metadata, operation/transaction summaries, counts and cursors. Bundles are allowlisted at server startup; this is not arbitrary filesystem access. Bundle load is idempotent but creates local state; existing-case load is read-only. |
| `investigate_failure` | Case ID, exact revision, transaction selector | Same AnalysisResult as REST, including normalized graph and explanation. May persist a derived analysis; performs no target HTTP requests. |
| `get_evidence` | Case ID, exact revision, 1–50 evidence IDs | Sanitized evidence only, with source/locator/coverage metadata. |

Read-only catalog pagination is accessible through `load_investigation` with optional `catalog` (`transactions` or `operations`) and `cursor` on an existing-case request. First response contains at most 50 of each. Reject bundle ID plus cursor. Validate mutually exclusive inputs in the tool schema and handler. No separate tracing, logs, visualization, export, discovery, or execution tool is needed initially; the analysis already supplies the useful facts.

The stdio adapter forwards a fixed startup-configured backend URL and local access token; tool arguments cannot change the destination. Backend unavailability produces a clear startup/actionable connection error. Diagnostics go to stderr; stdout is reserved for protocol messages. P0 targets one explicitly tested desktop MCP client plus the official SDK test client. Generic compatibility is a goal, not a claim that all clients were tested.

## Local security boundary

- Bind services to `127.0.0.1`; reject unexpected Host headers and browser Origins. Exact web origin allowlist, no wildcard CORS. Loopback alone is insufficient authorization against hostile web pages.
- Generate a short-lived local session token at startup, pass it to the MCP subprocess through its environment, and let the user paste it into the local web session (memory only). Do not include it in URLs, bundles, logs, screenshots, or tracked files. Require it on evidence and mutation endpoints; compare safely. This is local access protection, not multi-user auth.
- Import defaults: at most 10 MiB total, 5,000 events, 20 files, 256 KiB per JSONL record, depth 32, bounded schema traversal. No archives, compressed inputs, URL imports, or executable content. JSON only for OpenAPI/workflow in P0. Reject non-finite numbers, invalid UTF-8, duplicate JSON keys, unsafe reference resolution, and excessive nesting.
- All `$ref` values must be internal fragments. Preflight before invoking validators, supply a resolver with no network or filesystem retrieval, and cap recursive expansion. File/HTTP references are rejected, even when a library could resolve them.
- Redact Authorization, Cookie/Set-Cookie, passwords, tokens, API keys, card fields, configured JSON pointers, and query secrets before persistence. No claim of universal PII detection. P0 demo data must be entirely synthetic. Redacted portions are marked unavailable for validation; do not replace them with a string and validate that string as real data.
- Treat logs, contract descriptions, repository comments, and model output as untrusted text. They cannot grant access, change the tool destination, or authorize actions. Escape UI/Mermaid labels, disallow HTML, and do not interpolate evidence into shell commands.
- P1 repository scanning: explicit startup-approved roots only; canonical containment checks on Windows, case-insensitive boundary comparison, reject junctions/reparse points and symlinks, exclude `.git`, `.env*`, dependency/build trees and binary files. Cap 200 `.py` files/5 MiB total. Read AST only; never import or run the target repository. MCP access does not imply code access.

## Test Lab design and execution policy

P0 has no HTTP execution endpoint or arbitrary request executor. The developer-owned demonstration runner uses only its bundled services and synthetic payloads. It sends generated observations through ordinary import routes and writes a separate test report with those case/revision IDs, code/input digests, actual assertions and exit status. Show the report beside the UI; importing a report cannot create a verified badge. This is enough to verify the controlled correction without building a general-purpose proxy.

P1 generation flow: choose a documented operation → display contract source and observed evidence → choose an explicitly configured environment → fill required path/query/header inputs → create a synthetic body → validate supported constraints → preview method, URL, headers, side effects, and auth placeholders → export. OpenAPI server URLs are suggestions labeled unverified until the operator binds an environment. No URL is guessed from a service name. Auth requirements come from the selected contract; absence means unspecified, not anonymous access proven. Examples are proposed inputs, not known valid business records.

Default export is Bash cURL plus separate JSON body file (`--data-binary @request.json`); label the shell and do not claim PowerShell compatibility. Generate through a quoting routine, not concatenation of log content. Secrets use named environment placeholders with restricted identifiers. Preserve a visible list of unset variables. Postman export is P2. Test command-injection payloads, quotes, newlines, and secret exclusion before shipping export.

Integrated execution is a separate P1 gate with a high likelihood of deferral. If attempted, allow only the fixed synthetic origin `http://127.0.0.1:9080`, approved methods and exact path templates. Forbid DNS names, alternate IP spellings, credentials in URLs, proxies, redirects, external references, arbitrary ports and schemes. Validate the final serialized destination and operation, ignore environment proxy settings, set a 3-second total timeout and 1 MiB response cap, and capture evidence. Use no real credentials. Require one-shot human confirmation of method, final URL, body digest, and possible mutations; changes invalidate approval. Never auto-retry state-changing calls. The allowlist must be narrower than “all localhost,” since local machines host sensitive services. Remote sandbox execution is post-MVP. These controls follow the allowlist and redirect concerns in the [OWASP SSRF guidance](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html).

## Delivery and tradeoffs

Deliver a local runnable repository, dependency locks, synthetic demo, and recorded demo evidence. No cloud deployment in T00 or by default during the event. An independently accessible web UI means independent of an AI chat client, not publicly hosted. Public hosting requires a separately authorized design for authentication, tenant isolation, retention, and outbound access.

Tradeoffs accepted: SQLite and synchronous analysis limit concurrency; imported snapshots are not live truth; supported OpenAPI constraints are narrower than full specification compliance; deterministic explanations are less conversational; stdio needs a local backend. These are deliberate scope limits.

## Unresolved choices with executable defaults

| Choice | Default | Resolve when |
|---|---|---|
| Exact dependency versions | Python 3.12 / Node 22; tested stable SDK and frontend releases, locked | T01 smoke test; record versions and host |
| MCP demonstration host | One installed client supporting local stdio; SDK client is integration test | T04; if no UI host is available, record SDK invocation and disclose it |
| Organizer/Marketplace packaging | Local demo and generic MCP setup; no assumed store API | T01 verify organizer details; T09 package according to confirmed instructions |
| Remote MCP | Deferred; future Streamable HTTP with real authentication | After event, only if a verified distribution requirement needs it |
| Hosted LLM explanations | None; deterministic web templates and external MCP client | After demand and privacy validation |
| Branding and license | Temporary name; no distribution license asserted | Before public release, user decision required |
| Source discovery depth | FastAPI literal syntax only; imported OpenAPI is authoritative for validation | T10 only after P0 gates |

No unresolved choice should block the first deterministic slice. A changed default must be recorded here and in the progress log with impact on scope and tests.
