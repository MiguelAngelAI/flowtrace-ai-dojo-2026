# Architecture and supported semantics

FlowTrace is a deterministic, single-operator investigation workspace. It analyzes
imported evidence; it does not observe production, execute user-supplied requests,
inspect arbitrary repositories or prove production fixes. The implemented P0 is
the maintenance baseline. Deferred P1/P2 plans in the historical archive are not
implemented requirements.

## Components and data flow

```text
JSON / JSONL + OpenAPI JSON + optional workflow
    -> bounded intake -> redaction -> immutable SQLite revision
    -> deterministic catalog / correlation / contract analysis
    -> shared REST DTOs -> Next.js workspace or MCP stdio adapter
```

The canonical models are Pydantic classes in [domain](../backend/flowtrace/domain/).
Transport DTOs live in [transport.py](../backend/flowtrace/domain/transport.py);
[the schema snapshot](evidence/T04_SCHEMAS.json) and generated
frontend types are checked against them. Domain rules have no transport,
storage-framework or LLM dependency. The application layer selects case/revision,
resolves sources and constructs results. FastAPI owns persistence; the MCP
adapter calls that same backend, not a second engine/database.

The UI uses Next.js/React, Tailwind and React Flow. It renders the returned facts
and deterministic Technical Understand It templates; it does not independently
diagnose a case. There is no beginner/expert model, hosted LLM, job queue, graph
database, ORM, vector search, multi-user authentication or request-execution API.
Dependencies are pinned in the Python and application lockfiles. The separate
Remotion project is presentation tooling only.

## Persistence and identity

SQLite stores investigations and immutable revision snapshots, plus schema version
and durable bundle mappings. Writes use `BEGIN IMMEDIATE`, foreign keys and a
250 ms busy timeout. Revision update/delete triggers protect snapshots. Explicit
whole-case deletion removes its revisions and bundle mappings atomically, temporarily
dropping/restoring the revision-delete guard within that transaction.

There are no separate normalized evidence/analysis tables or persisted analysis
cache. Analysis is recomputed for the selected revision. Contract preparation is
reused only within that analysis, keyed by case, revision, source, binding, digest
and schema bytes; each event still executes its own checks. No cross-request cache
can substitute another case's expectation.

Imports specify `base_revision`; stale writers receive a conflict. An identical
repeat at the current base is idempotent. A new filename can identify a separate
source even with identical bytes. Raw-byte SHA-256 identifies input content, not
authenticity or permission to retain raw evidence. Persistence contains sanitized
canonical JSON, availability and provenance, not a raw upload copy.

Source identity includes case, digest, filename, binding, kind, mapping and
redaction configuration. Event identity uses source and locator. Evidence identity
includes case, revision, source, locator, excerpt hash and availability. Evidence
IDs are deliberately revision-scoped; a bare ID cannot retrieve another case.
Physical JSONL lines and JSON array indices are retained despite rejected records.

## Intake contract and limits

The `flowtrace-v1` mapping accepts a multipart `manifest` JSON field and one file
field per declared `upload_id`. The manifest contains `schema_version`,
`base_revision`, `files` and optional `contract_selections`; selection-only
imports can send an empty files array. Consult the canonical intake models and
[synthetic fixture generator](../scripts/t05_browser_fixtures.py) for executable
examples. Unknown mapping/manifest fields are rejected.

| Kind | Accepted content |
|---|---|
| `events_json` | JSON array of captured events |
| `events_jsonl` | One captured JSON event per physical line |
| `openapi_json` | OpenAPI 3.0.x / 3.1.x JSON document |
| `http_example_json` | A declared HTTP example, never observed graph evidence |
| `workflow_json` | Expected operations and conditional ordering, not execution |

YAML, archives, URLs and filesystem paths are not input formats. Uploaded names
and payloads are data, never paths to follow. Each source has a manifest-declared
service, environment and API version; missing event bindings remain unknown,
whereas contracts require all three.

| Boundary | Limit |
|---|---|
| Raw uploaded bytes / files | 10 MiB total / 20 files |
| Imported and retained events | 5,000 per case revision |
| JSONL line | 256 KiB |
| Parsed JSON | depth 32; 50,000 nodes per document |
| Manifest / multipart overhead | 128 KiB / 256 KiB |
| Retained sources / snapshot | 100 sources / 32 MiB |

Request bodies are bounded before persistence and do not spool raw files to disk.
Resource-limit failures are atomic. Malformed JSONL records can produce safe
partial-intake diagnostics, without echoing raw text; an accepted partial import
is not a claim that every input record was understood.

Events use `event_type`, `direction`, `timestamp`, `trace_id`, `span_id`,
`parent_span_id`, `request_id`, `parent_request_id`, `attempt` and `http`.
Aware timestamps normalize to UTC and retain `timestamp_raw`; naive/malformed
values never receive an invented zone. Blank/all-zero IDs are unavailable;
otherwise spelling is preserved. Attempts are nonnegative. A normalized HTTP
path drops its query string; this does not prove complete query capture.

Captured values distinguish `present` (including JSON null), `not_captured`,
`absent_on_wire`, `redacted`, `truncated` and `unparseable`. Unavailable
captures cannot carry an ordinary observed value. Redacted parts conservatively
make the affected body unavailable to checks; a replacement null is never evidence
that null was sent. Captured headers/query are retained, but parameter-validation
semantics are outside P0.

## Redaction and source selection

Redaction recognizes configured sensitive keys, authorization/cookies/passwords,
tokens/API keys/card fields, Bearer/Basic text, PEM, URL user information, selected
query assignments and configured RFC 6901 pointers. Pointer context can be record-
or document-relative. This is bounded sanitization, not a universal PII detector.

Secret-bearing keys, bindings and pointers that cannot be safely represented are
rejected instead of silently renamed. Schema property definitions such as
`password` are not automatically removed; concealed contract assertions cannot
be treated as known expectations. Import rules do not retroactively sanitize an
existing database. Keep real sensitive evidence out of the demo and tests.

Contract selection is keyed by service/environment/API version. A unique candidate
can be selected automatically or explicitly by `upload_id`/`source_id`.
Adding a second candidate makes an automatic choice unresolved; a valid explicit
selection persists. Missing/ambiguous selection is uncertainty, not a guessed
contract or permission to combine incompatible expectations.

## Supported OpenAPI body profile

Operation resolution uses method and normalized path; literal routes take
precedence over templates. Template segments match nonempty path segments without
backtracking. Response selection uses exact status, then status class, then
default. An observed error status and a contract violation are separate findings:
a declared 422 is not a schema discrepancy merely because it reports failure.

Supported JSON body assertions include `type`, `properties`, `required`,
`items`, `enum`, `minimum`, `maximum`, `minLength`, `maxLength`,
`additionalProperties`, internal `$ref`, OpenAPI nullable and direction-aware
readOnly/writeOnly. There is no implicit coercion. Absent-on-wire, unavailable,
empty object and present null have different meanings. Annotations/defaults
never execute or fill missing observed fields.

Preflight inspects internal references, including unused components, without
external resolution handlers. Remote/file refs, cycles and excessive expansion
are rejected or reported unavailable. Limits include expansion depth 64, reference
hops 16, 20,000 expanded nodes and 200 validation errors; exceeding a limit cannot
silently count as success. Literal examples/enum data are not interpreted as refs.

Unsupported assertions include format/pattern, compositions/conditionals, custom
dialects and boolean schemas. Their affected body checks are conservatively skipped;
supported unrelated operations can still be inspected. Query/header/path/cookie
parameter semantics, serialization styles and binary/multipart bodies are outside
this profile. A result without findings means only no violations in supported,
available checks; completeness remains explicit.

## Transaction correlation and workflow

Selectors specify environment, namespace, identifier and optional inclusive aware
start/end bounds. Namespaces include `trace_id`, `request_id:<service>`,
`event_id` and `business:<declared namespace>`. Unknown environments partition by
source instead of globally merging unknown data. A selection above 200 events
fails explicitly; it is not silently truncated. Catalogs default to 50, maximum
200, with signed cursors bound to case/revision/catalog/offset. Token rotation
invalidates existing cursors.

A shared trace provides membership, not causality. Request/response pairing
requires compatible service/environment/method/path/attempt and a shared request
ID or trace/span, uniqueness on both sides and absence of conflicting identifiers.
Exact duplicate identified observations may coalesce with all provenance retained;
unidentified events remain separate. Retries cannot be collapsed into one success.

Parent-span relationships require a unique parent in the same trace. Parent-request
relationships require explicit propagation configuration. Conflicts/cycles are
suppressed as a set, never resolved by convenient ordering. Off-selection evidence
can preserve an unresolved conflict without adding unselected graph nodes, so
selection cannot hide a competing parent.

Business associations require a declared namespace, configured complete string
request-body pointer and explicit source/target service/method/path rules. Up to
50 rules use a bounded time window (default 2 seconds, range 0–30). They do not
correct clock skew. A unique candidate is inferred/dashed, not established
causality or automatic membership expansion. Multiple alternatives stay unresolved;
there is no nearest-time guess or fallback over a conflicting explicit parent.

A workflow contains up to 100 unique steps and 200 DAG edges, using `always` or
`source_response_2xx` prerequisites. One source can be automatic; ambiguity needs
explicit selection. It must belong to the same case/revision/environment.
States: `observed`, `expected_but_not_observed`, `not_applicable`, `unknown`,
`conflict`. Prerequisites combine conjunctively: paired response attempts all
successful are true, failed are false, mixed or missing are unknown. An observed
successor contradicting a false prerequisite is a conflict. Every expectation
keeps its workflow source/pointer. Missing observation never means proven nonexecution.

## Results, graph and evidence

Outcomes are `issues_detected`, `no_issues_in_supported_checks` or
`insufficient_evidence`. Findings separate `verified_fact`,
`inferred_hypothesis` and `unknown` from fix verification. Imported results
remain `not_tested / schema_only`; only the separate bundled execution report
can assert `passed / integration_flow` for its own actual sandbox run.

All observed nodes and supported edges carry source evidence. Timestamp ordering
is presentation only. Safe Mermaid output uses generated IDs and bounded,
escaped labels; the UI uses plain React text, never arbitrary HTML. The graph
has a keyboard-accessible event/relationship alternative. Case, revision,
selection, partial evidence and error states stay visible across UI requests.

## REST and MCP boundary

REST exposes case create/read/delete, revision import, operation/transaction
catalogs, evidence lookup, analysis and durable loading of the built-in foundation-demo bundle.
See [API source](../backend/flowtrace/api/app.py) for exact routes and
[transport schemas](evidence/T04_SCHEMAS.json) for payloads.

All successful or handled error responses use an envelope with `schema_version`,
`request_id`, applicable `investigation_id`/`revision`, `data` and `error`.
Parity compares scoped content, not per-call request IDs. Unavailable observations during analysis produce structured insufficient-evidence
results. Unknown/cross-case/cross-revision IDs in evidence lookup return NOT_FOUND
for the whole request, not partial excerpts. The adapter exposes exactly:

| Tool | Request and scope |
|---|---|
| `load_investigation` | Exactly one of case ID or bundle ID; case catalog pagination requires revision; bundle mode disallows revision/catalog/cursor |
| `investigate_failure` | Case ID, revision, transaction selector and explicit correlation config |
| `get_evidence` | Case ID, revision and 1–50 evidence IDs |

Each tool accepts a typed `request` object. MCP schema/validation errors are tool
errors; a successfully transported backend envelope can still contain `error`.
Clients must inspect it. Official SDK 2.3.0/protocol 2026-07-28 was exercised with
real stdio calls; broader client compatibility remains unverified.

The backend URL is fixed to `http://127.0.0.1:8000`; alternate hosts, ports,
paths, proxy routing and redirects are rejected. Forwarding has a 10 second
timeout and 32 MiB cap. Stdout belongs to JSON-RPC; diagnostics go to stderr.

## Local security boundary

Backend and adapter share `FLOWTRACE_LOCAL_TOKEN`; the browser keeps it only in
memory. The persistent CLI backend uses ignored `artifacts/data/flowtrace.sqlite3`.
Tests inject temporary paths with `create_app(path, token=...)`.

Allowed Hosts are 127.0.0.1:8000 and localhost:8000. Browser Origins are
http://127.0.0.1:3000 and http://localhost:3000. Native clients without Origin still
need authorization. Duplicate security headers are rejected. CORS allows
GET/POST/DELETE and authorization/content-type only. Redaction, input limits,
internal refs and source isolation are enforced server-side.

These controls protect the tested local workflow, not Internet authentication,
tenant isolation or an arbitrary target runner. A hosted/multi-user service would
require separately authorized design and security work, not a public tunnel.
