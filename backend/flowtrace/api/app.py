"""Bounded in-memory HTTP intake with exact local access guards."""
import base64
import hashlib
import hmac
import json
import os
import secrets
from pathlib import Path
import uuid
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from pydantic import ValidationError, JsonValue
from starlette.datastructures import UploadFile
from starlette.exceptions import HTTPException
from starlette.formparsers import MultiPartParser, MultiPartException
from starlette.responses import JSONResponse, Response
from python_multipart.exceptions import MultipartParseError
from flowtrace.adapters.evidence import parse_json, canonical, InputError
from flowtrace.adapters.intake import MAX_BYTES
from flowtrace.adapters.sqlite import Store
from flowtrace.application.intake import IntakeService
from flowtrace.domain.intake import CreateCase, ImportManifest, IntakeError
from flowtrace.domain.models import Model

MAX_REQUEST = MAX_BYTES + 256 * 1024


from flowtrace.domain.transport import Envelope, AnalysisRequest
from flowtrace.application.transactions import TransactionService
from flowtrace.application.bundles import load_demo, delete_case


def response(request, data=None, error=None, status=200):
    return JSONResponse(Envelope(request_id=request.scope["state"]["request_id"],
        investigation_id=(data or {}).get("investigation_id"), revision=(data or {}).get("revision"),
        data=data, error=error).model_dump(mode="json"), status_code=status)


class MemoryMultipart(MultiPartParser):
    # The complete request is bounded BEFORE this parser. No spool can roll to disk.
    spool_max_size = MAX_REQUEST + 1


class Boundary:
    def __init__(self, app, token, hosts, origins):
        self.app, self.token, self.hosts, self.origins = app, token.encode(), hosts, origins

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        scope.setdefault("state", {})["request_id"] = uuid.uuid4().hex
        request = Request(scope)
        pairs = scope["headers"]
        headers = dict(pairs)
        origin = headers.get(b"origin")
        async def reject(code, status):
            result = response(request, error=code, status=status)
            result.headers["Cache-Control"] = "no-store"
            result.headers["X-Content-Type-Options"] = "nosniff"
            # A trusted local browser must be able to read a sanitized rejection.
            # Untrusted or duplicate Host/Origin headers never receive CORS access.
            if (origin is not None and origin.decode("latin1") in self.origins
                    and headers.get(b"host", b"").decode("latin1") in self.hosts
                    and all(sum(k == name for k, _ in pairs) == 1 for name in (b"host", b"origin"))):
                result.headers["Access-Control-Allow-Origin"] = origin.decode("latin1")
                result.headers["Vary"] = "Origin"
            await result(scope, receive, send)
        if any(sum(k == name for k, _ in pairs) > 1 for name in (b"host", b"origin", b"authorization", b"content-length")):
            return await reject("FORBIDDEN", 403)
        if headers.get(b"host", b"").decode("latin1") not in self.hosts or (origin is not None and origin.decode("latin1") not in self.origins):
            return await reject("FORBIDDEN", 403)
        if scope["method"] == "OPTIONS" and origin:
            requested = headers.get(b"access-control-request-headers", b"").lower().split(b",")
            if headers.get(b"access-control-request-method") not in (b"GET", b"POST", b"DELETE") or any(x.strip() not in (b"authorization", b"content-type", b"") for x in requested):
                return await reject("FORBIDDEN", 403)
            return await Response(status_code=204, headers={"Access-Control-Allow-Origin": origin.decode(),
                "Access-Control-Allow-Methods": "GET, POST, DELETE", "Access-Control-Allow-Headers": "Authorization, Content-Type", "Vary": "Origin"})(scope, receive, send)
        if not hmac.compare_digest(headers.get(b"authorization", b""), b"Bearer " + self.token):
            return await reject("FORBIDDEN", 403)
        if b"content-encoding" in headers:
            return await reject("UNSUPPORTED_FORMAT", 415)
        try:
            length = int(headers.get(b"content-length", b"0"))
            if length < 0:
                raise ValueError
        except ValueError:
            return await reject("INVALID_INPUT", 400)
        if length > MAX_REQUEST:
            return await reject("LIMIT_EXCEEDED", 413)
        chunks, size = [], 0
        while True:
            message = await receive()
            if message["type"] == "http.disconnect":
                return
            chunk = message.get("body", b"")
            size += len(chunk)
            if size > MAX_REQUEST:
                return await reject("LIMIT_EXCEEDED", 413)
            chunks.append(chunk)
            if not message.get("more_body", False):
                break
        if b"content-length" in headers and size != length:
            return await reject("INVALID_INPUT", 400)
        body = b"".join(chunks)
        async def bounded_receive():
            return {"type": "http.request", "body": body, "more_body": False}
        async def guarded_send(message):
            if message["type"] == "http.response.start":
                message["headers"].extend([(b"cache-control", b"no-store"), (b"x-content-type-options", b"nosniff")])
                if origin:
                    message["headers"].extend([(b"access-control-allow-origin", origin), (b"vary", b"Origin")])
            await send(message)
        try:
            await self.app(scope, bounded_receive, guarded_send)
        except Exception:
            # Do not serialize exception messages or untrusted input, or log raw evidence.
            await response(request, error="INTERNAL_ERROR", status=500)(scope, receive, send)


def create_app(path=None, *, token=None):
    token = token or secrets.token_urlsafe(32)
    if len(token) < 32 or not token.isascii():
        raise ValueError("Use a strong ASCII local token of at least 32 characters")
    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
    service = IntakeService(Store(path or Path("artifacts/data/flowtrace.sqlite3")))
    app.state.service, app.state.local_token = service, token
    app.add_middleware(Boundary, token=token, hosts={"127.0.0.1:8000", "localhost:8000"},
                       origins={"http://127.0.0.1:3000", "http://localhost:3000"})

    @app.exception_handler(IntakeError)
    async def intake_error(request, exc):
        return response(request, error=exc.code, status=exc.status)

    async def invalid(request, exc):
        return response(request, error="INVALID_INPUT", status=400)
    for error_type in (ValidationError, RequestValidationError, InputError):
        app.add_exception_handler(error_type, invalid)
    @app.exception_handler(HTTPException)
    async def http_error(request, exc):
        return response(request, error="NOT_FOUND" if exc.status_code == 404 else "INVALID_INPUT", status=exc.status_code)

    async def json_model(request, model):
        if request.headers.get("content-type", "").split(";")[0] != "application/json":
            raise IntakeError("UNSUPPORTED_FORMAT", 415)
        return model.model_validate_json(canonical(parse_json(await request.body())))

    @app.post("/api/v1/investigations", response_model=Envelope)
    async def create(request: Request):
        data = service.store.create(await json_model(request, CreateCase))
        return response(request, dict(investigation_id=data["id"], **data), status=201)

    @app.post("/api/v1/investigations/{case_id}/imports", response_model=Envelope)
    async def imports(case_id: str, request: Request):
        uploads = {}
        content_type = request.headers.get("content-type", "")
        if content_type.split(";")[0] == "application/json":
            manifest = await json_model(request, ImportManifest)
            if manifest.files:
                raise IntakeError()
        elif content_type.startswith("multipart/form-data;"):
            parser = MemoryMultipart(request.headers, request.stream(), max_files=20, max_fields=1, max_part_size=128 * 1024)
            try:
                form = await parser.parse()
                try:
                    values = form.multi_items()
                    manifests = [value for key, value in values if key == "manifest" and isinstance(value, str)]
                    if len(manifests) != 1:
                        raise IntakeError()
                    manifest = ImportManifest.model_validate_json(canonical(parse_json(manifests[0].encode())))
                    for key, value in values:
                        if isinstance(value, UploadFile):
                            if key in uploads or key == "manifest":
                                raise IntakeError()
                            uploads[key] = (value.filename, await value.read())
                        elif key != "manifest":
                            raise IntakeError()
                finally:
                    await form.close()
            except (MultiPartException, MultipartParseError):
                for upload in parser._files_to_close_on_error:
                    upload.close()
                raise IntakeError() from None
        else:
            raise IntakeError("UNSUPPORTED_FORMAT", 415)
        return response(request, service.import_files(case_id, manifest, uploads))

    def revision_value(request, *, required=False):
        value = request.query_params.get("revision")
        if value is None and not required:
            return None
        if value is None or not value.isascii() or not value.isdigit() or len(value) > 9:
            raise IntakeError()
        return int(value)

    @app.get("/api/v1/investigations/{case_id}", response_model=Envelope)
    async def get_case(case_id: str, request: Request):
        data = service.get_case(case_id, revision_value(request))
        for kind in ("operations", "transactions"):
            data[kind] = page(case_id, data["revision"], kind, None, 50)
        return response(request, data)

    @app.get("/api/v1/investigations/{case_id}/evidence", response_model=Envelope)
    async def evidence(case_id: str, request: Request):
        revision = revision_value(request, required=True)
        ids = request.query_params.getlist("evidence_ids")
        return response(request, dict(investigation_id=case_id, revision=revision,
                                     evidence=service.evidence(case_id, revision, ids), truncated=False))

    def page(case_id, revision, kind, cursor, limit):
        if not 1 <= limit <= 200:raise IntakeError()
        if kind == "operations":
            items = service.catalog(case_id, revision)
            extra = {}
        else:
            catalog = TransactionService(service).catalog(case_id, revision)
            items = [entry.model_dump(mode="json") for entry in catalog.entries]
            extra = {"unassigned_count":len(catalog.unassigned_event_ids),"excluded_example_count":len(catalog.excluded_example_ids)}
        offset = 0
        try:
            if cursor:
                if len(cursor)>2048:raise ValueError
                raw = base64.urlsafe_b64decode(cursor.encode())
                payload, signature = raw[:-32], raw[-32:]
                if not hmac.compare_digest(signature,hmac.digest(token.encode(),payload,"sha256")):raise ValueError
                cid, rev, catalog_kind, offset = json.loads(payload)
                if (cid,rev,catalog_kind)!=(case_id,revision,kind) or type(offset) is not int or not 0 <= offset < len(items):raise ValueError
        except (ValueError,TypeError,UnicodeError):raise IntakeError() from None
        next_cursor = None
        if offset+limit<len(items):
            payload=canonical([case_id,revision,kind,offset+limit])
            next_cursor=base64.urlsafe_b64encode(payload+hmac.digest(token.encode(),payload,"sha256")).decode()
        return dict(investigation_id=case_id,revision=revision,**{kind:items[offset:offset+limit]},next_cursor=next_cursor,truncated=next_cursor is not None,**extra)

    @app.get("/api/v1/investigations/{case_id}/operations", response_model=Envelope)
    @app.get("/api/v1/investigations/{case_id}/transactions", response_model=Envelope)
    async def catalog_route(case_id: str, request: Request):
        try:limit=int(request.query_params.get("limit","50"))
        except ValueError:raise IntakeError() from None
        return response(request,page(case_id,revision_value(request,required=True),request.url.path.rsplit("/",1)[-1],request.query_params.get("cursor"),limit))

    @app.post("/api/v1/investigations/{case_id}/analyses", response_model=Envelope)
    async def analyses(case_id: str, request: Request):
        data=await json_model(request,AnalysisRequest)
        result=TransactionService(service).analyze(case_id,data.revision,data.selector,data.config)
        return response(request,result.model_dump(mode="json"))

    @app.post("/api/v1/bundles/{bundle_id}/load", response_model=Envelope)
    async def bundle(bundle_id: str, request: Request):
        case=load_demo(service.store,bundle_id)
        data=service.get_case(case)
        for kind in ("operations","transactions"):data[kind]=page(case,data["revision"],kind,None,50)
        return response(request,data)

    @app.delete("/api/v1/investigations/{case_id}", response_model=Envelope)
    async def remove(case_id: str, request: Request):
        delete_case(service.store,case_id)
        return response(request,dict(investigation_id=case_id,deleted=True))
    return app


def main():
    import uvicorn
    token = os.environ.get("FLOWTRACE_LOCAL_TOKEN")
    if not token:
        raise SystemExit("Set FLOWTRACE_LOCAL_TOKEN to a strong local session token; do not put it in a URL.")
    uvicorn.run(create_app(token=token), host="127.0.0.1", port=8000, access_log=False, log_level="critical")


if __name__ == "__main__":
    main()
