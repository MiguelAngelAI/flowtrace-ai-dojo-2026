# T02 persisted intake: implemented profile

**T07 security correction:** configured redaction pointers that themselves contain
recognized secret text are rejected atomically before persistence; pointers are
never silently renamed. Complete and incomplete private-key blocks are redacted
with bounded scans. This does not retroactively sanitize older databases and is
not universal PII detection. See [release audit](T07_RELEASE_READINESS.md).

Implemented on the competitive branch from accepted T01 `9d96f933b653564de7c082d5958b0c5c5c5cbb13`. This is an intake slice, not transaction analysis. See [verification](T02_VERIFICATION.md), [architecture](ARCHITECTURE.md) and [canonical task](prompts/T02_FOUNDATION.md).

## Run locally

Use Python 3.12 on Windows x64. From the competitive worktree, in PowerShell:

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip install --require-hashes --only-binary=:all: -r requirements-win-py312.lock
.venv/Scripts/python.exe -m pip install --no-deps --no-build-isolation -e .
$env:FLOWTRACE_LOCAL_TOKEN = (.venv/Scripts/python.exe -c 'import secrets; print(secrets.token_urlsafe(32))')
.venv/Scripts/python.exe -m flowtrace.api.app
```

Create the environment only if absent. The generated token stays in the process environment; do not print, persist, commit or place it in a URL. API clients send `Authorization: Bearer <session token>`. The server binds only `127.0.0.1:8000`, disables access logs and stores sanitized SQLite state at ignored `artifacts/data/flowtrace.sqlite3`. Library callers may use `create_app(path, token=...)`; omitting the token generates one in memory. A restart generates a different token unless the operator explicitly supplies the same session value. This is single-operator local protection, not tenant authorization.

Exact accepted Hosts: `127.0.0.1:8000`, `localhost:8000`. Browser Origins: `http://127.0.0.1:3000`, `http://localhost:3000`; absent Origin is allowed for authenticated native clients. Wrong/missing token, unexpected/duplicate Host, Origin or Authorization are rejected. Trusted-origin CORS preflight exposes no case data and permits only GET/POST and Authorization/Content-Type headers. CORS alone never authorizes a data request.

## Manifest and upload protocol

Create with `POST /api/v1/investigations`, JSON `{"name":"Synthetic checkout","description":"Optional"}`. It returns revision 0. Import with `POST /api/v1/investigations/{id}/imports`: multipart field `manifest` contains JSON; each file field name equals its manifest `upload_id`. Filenames are labels, never paths. Reject slash/backslash/colon/NUL names, duplicate upload fields, undeclared files and missing files. Selection-only imports use JSON with an empty `files` array.

```json
{
  "schema_version": "1.0",
  "mapping_profile": "flowtrace-v1",
  "base_revision": 0,
  "files": [
    {"upload_id":"events","kind":"events_jsonl","service":"payments","environment":"demo","api_version":"1","redact_pointers":["/http/request/body/value/private_note"]},
    {"upload_id":"contract","kind":"openapi_json","service":"payments","environment":"demo","api_version":"1"}
  ],
  "contract_selections": [
    {"service":"payments","environment":"demo","api_version":"1","upload_id":"contract"}
  ]
}
```

Kinds: `events_json` (array), `events_jsonl` (one object per physical line), `openapi_json` (OpenAPI 3.0.x/3.1.x JSON), `http_example_json` (one event object, always marked example), `workflow_json` (bounded declaration below). No YAML, archives, URL/path imports, guessed log envelopes or alias mappings. Unknown manifest fields are errors. Pydantic definitions in `domain/intake.py` and `domain/models.py` own input/event schemas.

Limits: 10 MiB total uploaded bytes, 20 files/request, 5,000 event records/request, 256 KiB/JSONL line, JSON depth 32 and 50,000 parsed nodes/document. HTTP framing/manifest overhead is limited to an additional 256 KiB; manifest multipart field to 128 KiB. Limits are enforced even without Content-Length. The entire bounded HTTP request is read into memory before multipart parsing; its spool threshold exceeds that request cap. Raw uploads never roll to disk. Resource-limit failures reject the complete import atomically. Additional T02 safety caps: 5,000 retained events, 100 retained sources and 32 MiB serialized snapshot per revision. Histories consume additional disk space; there is no retention/delete feature yet.

## Mapping profile `flowtrace-v1`

Supported record keys: `event_type`, `direction`, `timestamp`, `trace_id`, `span_id`, `parent_span_id`, `request_id`, `parent_request_id`, `attempt`, `http`. Unknown keys cause a per-record diagnostic, preventing forged findings/verification metadata from acquiring authority. Arbitrary log adapters, error/attribute/correlation-namespace mappings and service alias inference are deferred; those values can remain in a captured body if needed, as untrusted evidence.

- `event_type`: request/response/log/span/example/unknown; omitted means unknown. `direction`: request/response, default request. A request/response type conflicting with direction is rejected.
- Service/environment/API version come from the manifest and are explicitly **declared**, not discovered. Missing service/environment on events is allowed and flagged `unbound_service`; contracts require all three bindings. Missing event API version cannot silently pick a contract.
- Timestamp strings with a timezone normalize to UTC, preserving `timestamp_raw`; naive/malformed strings remain invalid with no invented instant. Missing timestamps remain missing. No local timezone is assumed.
- IDs preserve spelling. Empty/whitespace-only/all-zero identifiers become unavailable in the normalized projection and receive quality flags; sanitized source evidence still retains the original observation. No ID joining, pairing, causality, retry inference or graph is implemented.
- `attempt` is a nonnegative integer. HTTP has optional `method`, service-relative `path`, `request`, `response`; messages have optional status, body, headers and query. Body/header/query use the T01 `CapturedValue` envelope. Only `state=present` carries `value`, including explicit null. Other states: not_captured/absent_on_wire/redacted/truncated/unparseable. Header/query values are retained evidence; T02 does not validate HTTP parameter semantics.
- Query is removed from the normalized path without inventing a complete query capture. A redacted path is conservatively unavailable. Redacted capture subtrees make that entire capture unavailable for T01 checks; unaffected properties are not selectively validated yet.
- HTTP examples are labeled examples irrespective of the uploaded type. Workflows follow the published schema_version/workflow_id/environment/steps/dependencies format: at most 100 unique steps/operations and 200 edges, known endpoints, acyclic, conditions `always` or `source_response_2xx`. They are stored as declarations, never executed or evaluated in T02.

JSON array locators retain original indices; rejected entries become null placeholders. JSONL storage uses a sanitized `lines` object keyed by original one-based physical line number. `/lines/3/http/...` maps to line 3 plus `/http/...` in retrieval. A final newline does not introduce a record; blank interior lines are rejected records. Malformed/duplicate-key JSONL lines retain only safe diagnostics, not their raw text. JSON documents with duplicate keys, invalid UTF-8, nonfinite numbers or structural errors are rejected wholesale. Accepted/rejected counts refer to the submitted records; repeating an import reports those counts but adds no events.

## Redaction, integrity and persistence

Policy `flowtrace-redaction-1` masks case-insensitive Authorization, Proxy-Authorization, Cookie/Set-Cookie, password/passwd, secret/client-secret, token/access/refresh/id-token, API-key/X-API-key, card/card-number/credit-card/PAN/CVV/CVC keys. Free text additionally filters recognizable Bearer/Basic credentials, private-key blocks, selected `key=value` forms, URL userinfo and sensitive query values. There is **no universal secret/PII detector**. Supply configured RFC 6901 pointers for otherwise unrecognized sensitive fields. Pointers are record-relative for events/JSONL/examples and document-relative for contracts/workflows. Their configuration and affected paths are saved with the source.

Structured secrets are replaced with null in sanitized source evidence, with explicit redaction paths/availability; the normalized capture removes `value` and becomes redacted. These placeholders are never validated as actual observations. Unrecognized records are discarded from sanitized evidence but retain safe rejection locators/counts. Metadata/free text is sanitized too; unsafe binding text is rejected. Object keys that themselves match secret text patterns are rejected rather than renamed and corrupting pointers.

OpenAPI property definitions such as a schema property named `password` remain definitions. Examples/defaults/descriptions can be redacted. A redaction affecting a contract assertion is rejected, so a hidden constraint never silently becomes a different expectation. Both raw and sanitized contracts undergo bounded T01 validation with external references disabled; sanitized operation catalog entries expose unsupported schema keywords and body-only coverage. Catalog fields include resolved operation schemas, responses, parameters and security declarations, but those last two are not validated or executed.

Source IDs derive from case, exact original-byte digest, filename, binding, kind, mapping and redaction configuration. Thus the same file/binding is idempotent, while differently named sources preserve separate observations. IDs do not prove authenticity. Original SHA-256 is case-private; sanitized SHA-256 hashes canonical JSON. No original bytes are persisted. Each event ID derives from case/source/locator, not time. Evidence IDs include case/revision/source/sanitized hash/locator/availability; they are stable within a revision and intentionally differ across revisions. Excerpt SHA-256 verifies the retrieved sanitized value.

SQLite uses stdlib `sqlite3`, foreign keys, schema version 1, `BEGIN IMMEDIATE`, a 250 ms busy timeout and explicit rollback. The implementation stores bounded immutable JSON snapshots in `revisions`, case metadata/current revision in `investigations`, and the schema marker in `schema_version`. Source/event/contract/workflow/evidence indexes live inside each snapshot; dedicated normalized tables are deferred until query needs justify them. Update/delete triggers prevent modifying old revision rows. This trades storage duplication for simple atomicity in the bounded P0 workload. A failed snapshot or revision-pointer write leaves the old revision intact. `BUSY` is retriable; there is no silent writer overwrite or background worker.

Contract selections are keyed by service/environment/API version, resolved to same-case source IDs before commit. Exactly one source ID or incoming upload ID is required. Omitted explicit choices persist. One candidate produces a recorded automatic choice; a second conflicting candidate invalidates an automatic choice to unresolved. Explicit choices remain until replaced. Stale base revision returns 409, even for a replay using an old base. Identical imports/selections against the current base return the existing revision. Historical selections never change.

## Retrieval and T01 compatibility

- `GET /api/v1/investigations/{id}?revision=N` returns metadata, source inventory/counts, selection snapshot and intake-only coverage; omitted revision means current.
- `GET /api/v1/investigations/{id}/operations?revision=N&limit=50` returns the catalog; max page size 200. Opaque signed cursors bind case/revision/offset and local token, so token rotation invalidates them explicitly.
- `GET /api/v1/investigations/{id}/evidence?revision=N&evidence_ids=ID` accepts repeated evidence_ids, 1–50 unique IDs. Unknown/cross-case/cross-revision IDs return 404 as a whole, never partial cross-scope results. Excerpts include original line/pointer, hashes, availability/redaction paths and `unverified_imported_evidence` trust.

Success/error envelopes contain schema_version/request_id and applicable result case/revision, plus data or a safe error code. Errors do not echo library exceptions/raw inputs. Responses use JSON, no-store and nosniff. No analysis, transaction, execution, bundle, deletion or product MCP route is added. No UI renders this content yet.

Internal `IntakeService.events()` exposes typed stored events for the next task. `operation_inputs()` projects a selected persisted event and that revision's contract into T01's document interface, preserving original source references. T01 analysis IDs now include the observation root reference to distinguish multiple records in one source. Actual tests resolve every resulting finding reference through the persisted evidence service, including component-schema constraints. This is single-operation compatibility only; it does not implement T03.
