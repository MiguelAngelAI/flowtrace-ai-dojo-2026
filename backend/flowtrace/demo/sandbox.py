"""Three actual FastAPI services executed through fixed, socket-free ASGI transports.

Captures observe serialized HTTP traffic at the transport boundary. They do not
generate responses, infer outcomes or load test oracles. IDs/fixture time are
logical; execution timestamps use the real Costa Rica clock.
"""
from copy import deepcopy
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
from typing import Any, Literal

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
import httpx2 as httpx
from pydantic import BaseModel, ConfigDict, Field

from .contracts import PATHS, SAMPLE_INPUT

CR = timezone(timedelta(hours=-6), "America/Costa_Rica")
LOGICAL_START = datetime(2026, 11, 20, 15, tzinfo=timezone.utc)


def now() -> str:
    return datetime.now(CR).isoformat()


def canonical(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")


def digest(value: bytes) -> str:
    return sha256(value).hexdigest()


def implementation_digests() -> dict[str, str]:
    return {f"backend/flowtrace/demo/{p.name}": digest(p.read_bytes()) for p in sorted(Path(__file__).parent.glob("*.py"))}


class PaymentInput(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    order_id: str
    amount: int = Field(ge=1)
    currency: Literal["CRC", "USD"]


class ReservationInput(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    order_id: str
    sku: str
    quantity: int = Field(ge=1)


class OrderInput(PaymentInput):
    sku: str
    quantity: int = Field(ge=1)


@dataclass
class Execution:
    run_id: str
    trace_id: str
    corrected: bool
    started_at: str
    finished_at: str
    status: int
    response: dict[str, Any]
    state_before: dict[str, Any]
    state_after: dict[str, Any]
    events: list[dict[str, Any]]
    exchanges: list[dict[str, Any]]
    assertions: dict[str, bool]
    implementation_digests: dict[str, str]

    @property
    def passed(self) -> bool:
        return bool(self.assertions) and all(self.assertions.values())

    def report(self) -> dict[str, Any]:
        return {**asdict(self), "schema_version": "t06-local-1", "input": dict(SAMPLE_INPUT),
                "input_sha256": digest(canonical(SAMPLE_INPUT)), "exit_status": 0 if self.passed else 1,
                "verification": {"status": "passed" if self.corrected and self.passed else "failed",
                                 "scope": "integration_flow", "authority": "local_harness_execution"},
                "limitations": ["Only the bundled sandbox input and selected mapping were executed.",
                                "Logical event time is not actual execution time.",
                                "This local report is not signed or an importable verification credential.",
                                "No production fix, external service or universal correctness is verified."]}


class CaptureTransport(httpx.AsyncBaseTransport):
    def __init__(self, sandbox: "Sandbox", service: str, app: FastAPI):
        self.sandbox, self.service = sandbox, service
        self.inner = httpx.ASGITransport(app=app)

    async def handle_async_request(self, request: httpx.Request) -> httpx.Response:
        # Deliberately no HTTPTransport fallback, DNS, proxy, redirect or URL option.
        expected = f"http://{self.service}.sandbox{PATHS[self.service]}"
        if str(request.url) != expected or request.method != "POST":
            raise ValueError("Only the bundled service endpoint is permitted")
        raw_request = await request.aread()
        self.sandbox.capture(self.service, request, "request", raw_request, media_type=request.headers.get("content-type"))
        response = await self.inner.handle_async_request(request)
        raw_response = await response.aread()
        self.sandbox.capture(self.service, request, "response", raw_response, response.status_code, response.headers.get("content-type"))
        self.sandbox.exchanges.append({"service": self.service, "method": request.method, "path": request.url.path,
            "request_id": request.headers["x-request-id"], "request_body_utf8": raw_request.decode("utf-8"),
            "request_content_type": request.headers.get("content-type"), "response_content_type": response.headers.get("content-type"),
            "request_sha256": digest(raw_request), "status": response.status_code,
            "response_body_utf8": raw_response.decode("utf-8"), "response_sha256": digest(raw_response)})
        return response

    async def aclose(self) -> None:
        await self.inner.aclose()


class Sandbox:
    def __init__(self, *, corrected: bool):
        self.corrected = corrected
        self.state: dict[str, Any] = {}
        self.events: list[dict[str, Any]] = []
        self.exchanges: list[dict[str, Any]] = []
        self.apps = {s: FastAPI(docs_url=None, redoc_url=None, openapi_url=None) for s in PATHS}
        self._routes()

    def reset(self) -> None:
        self.state = {"stock": {"SKU-DEMO-1": 10}, "payments": {}, "reservations": {}, "orders": {}}
        self.events, self.exchanges = [], []

    def capture(self, service: str, request: httpx.Request, direction: str, raw: bytes, status: int | None = None,
                media_type: str | None = None) -> None:
        timestamp = (LOGICAL_START + timedelta(milliseconds=10 * len(self.events))).isoformat(timespec="milliseconds").replace("+00:00", "Z")
        headers = request.headers
        body = {"state": "present", "media_type": media_type, "value": json.loads(raw)}
        observation = {"body": body}
        if direction == "response":
            observation["status"] = status
        record = {"event_type": direction, "direction": direction, "timestamp": timestamp,
                  "trace_id": headers["x-trace-id"], "span_id": headers["x-span-id"], "request_id": headers["x-request-id"],
                  "parent_span_id": headers.get("x-parent-span-id"), "parent_request_id": headers.get("x-parent-request-id"),
                  "attempt": 1, "http": {"method": request.method, "path": request.url.path, direction: observation}}
        self.events.append({"service": service, "record": record})

    async def call(self, service: str, payload: dict[str, Any], headers: dict[str, str]) -> httpx.Response:
        async with httpx.AsyncClient(transport=CaptureTransport(self, service, self.apps[service]),
                                     base_url=f"http://{service}.sandbox", trust_env=False, follow_redirects=False) as client:
            return await client.post(PATHS[service], json=payload, headers=headers)

    @staticmethod
    def child_headers(request: Request, service: str) -> dict[str, str]:
        trace = request.headers["x-trace-id"]
        return {"x-trace-id": trace, "x-request-id": f"{trace}-{service}-request", "x-span-id": f"{trace}-{service}-span",
                "x-parent-span-id": request.headers["x-span-id"], "x-parent-request-id": request.headers["x-request-id"]}

    def _routes(self) -> None:
        async def invalid(request: Request, exc: RequestValidationError) -> JSONResponse:
            missing_currency = request.url.path == "/payments" and any(e["type"] == "missing" and e["loc"] == ("body", "currency") for e in exc.errors())
            return JSONResponse(status_code=422, content={"error_code": "MISSING_CURRENCY" if missing_currency else "INVALID_INPUT",
                "message": "currency is required" if missing_currency else "Request does not match the sandbox contract"})
        for app in self.apps.values():
            app.add_exception_handler(RequestValidationError, invalid)

        @self.apps["payments"].post("/payments", status_code=201)
        async def payment(body: PaymentInput) -> dict[str, str]:
            pid = f"payment-{len(self.state['payments']) + 1}"
            self.state["payments"][pid] = body.model_dump()
            return {"payment_id": pid, "status": "authorized"}

        @self.apps["inventory"].post("/reservations", status_code=201)
        async def reservation(body: ReservationInput) -> Any:
            if self.state["stock"].get(body.sku, 0) < body.quantity:
                return JSONResponse(status_code=409, content={"error_code": "INSUFFICIENT_STOCK", "message": "Not enough sandbox stock"})
            rid = f"reservation-{len(self.state['reservations']) + 1}"
            self.state["stock"][body.sku] -= body.quantity
            self.state["reservations"][rid] = body.model_dump()
            return {"reservation_id": rid, "status": "reserved"}

        @self.apps["orders"].post("/orders", status_code=201)
        async def order(body: OrderInput, request: Request) -> Any:
            # The controlled defect is here, in executed mapping code, not the analyzer.
            mapped = {"order_id": body.order_id, "amount": body.amount}
            if self.corrected:
                mapped["currency"] = body.currency
            paid = await self.call("payments", mapped, self.child_headers(request, "payments"))
            if paid.status_code != 201:
                return JSONResponse(status_code=502, content={"order_id": body.order_id, "status": "failed", "error_code": "PAYMENT_REJECTED"})
            reserved = await self.call("inventory", {"order_id": body.order_id, "sku": body.sku, "quantity": body.quantity},
                                       self.child_headers(request, "inventory"))
            if reserved.status_code != 201:
                return JSONResponse(status_code=502, content={"order_id": body.order_id, "status": "failed", "error_code": "RESERVATION_REJECTED"})
            self.state["orders"][body.order_id] = body.model_dump()
            return {"order_id": body.order_id, "status": "confirmed"}

    async def execute(self, run_id: str) -> Execution:
        if not re.fullmatch(r"[a-z0-9-]{1,64}", run_id):
            raise ValueError("Invalid sandbox run identifier")
        started = now()
        self.reset()
        before = deepcopy(self.state)
        trace = f"t06-{run_id}"
        response = await self.call("orders", dict(SAMPLE_INPUT), {"x-trace-id": trace,
            "x-request-id": f"{trace}-orders-request", "x-span-id": f"{trace}-orders-span"})
        exchanges = {x["service"]: x for x in self.exchanges}
        payment = exchanges.get("payments", {})
        mapped = json.loads(payment.get("request_body_utf8", "{}"))
        expected_mapped = {"order_id": "o-17", "amount": 1250, **({"currency": "CRC"} if self.corrected else {})}
        assertions = {
            "full_orders_input": json.loads(exchanges["orders"]["request_body_utf8"]) == SAMPLE_INPUT,
            "mapping_payload": mapped == expected_mapped,
            "payment_status": payment.get("status") == (201 if self.corrected else 422),
            "orders_status": response.status_code == (201 if self.corrected else 502),
            "event_count": len(self.events) == (6 if self.corrected else 4),
            "exchange_count": len(self.exchanges) == (3 if self.corrected else 2),
            "inventory_invocation": ("inventory" in exchanges) == self.corrected,
            "reset_stock": before["stock"] == {"SKU-DEMO-1": 10},
            "reset_records": not any(before[k] for k in ("orders", "payments", "reservations")),
            "stock_effect": self.state["stock"]["SKU-DEMO-1"] == (9 if self.corrected else 10),
            "payment_effect": len(self.state["payments"]) == int(self.corrected),
            "reservation_effect": len(self.state["reservations"]) == int(self.corrected),
            "orders_effect": len(self.state["orders"]) == int(self.corrected),
            "outcome_body": response.json() == ({"order_id": "o-17", "status": "confirmed"} if self.corrected else
                {"order_id": "o-17", "status": "failed", "error_code": "PAYMENT_REJECTED"}),
            "payment_body": json.loads(payment.get("response_body_utf8", "{}")) == (
                {"payment_id": "payment-1", "status": "authorized"} if self.corrected else
                {"error_code": "MISSING_CURRENCY", "message": "currency is required"}),
        }
        if self.corrected:
            inventory = exchanges.get("inventory", {})
            assertions["inventory_status"] = inventory.get("status") == 201
            assertions["inventory_body"] = json.loads(inventory.get("response_body_utf8", "{}")) == {"reservation_id": "reservation-1", "status": "reserved"}
            assertions["inventory_payload"] = json.loads(inventory.get("request_body_utf8", "{}")) == {"order_id": "o-17", "sku": "SKU-DEMO-1", "quantity": 1}
        return Execution(run_id, trace, self.corrected, started, now(), response.status_code, response.json(), before,
                         deepcopy(self.state), deepcopy(self.events), deepcopy(self.exchanges), assertions, implementation_digests())
