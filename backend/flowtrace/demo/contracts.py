"""Declared demo expectations, independent of observations and engine findings."""
from typing import Any

PATHS = {"orders": "/orders", "payments": "/payments", "inventory": "/reservations"}
SAMPLE_INPUT = {"order_id": "o-17", "amount": 1250, "currency": "CRC", "sku": "SKU-DEMO-1", "quantity": 1}


def object_schema(properties: dict[str, Any]) -> dict[str, Any]:
    return {"type": "object", "properties": properties, "required": list(properties), "additionalProperties": False}


def contract(service: str) -> dict[str, Any]:
    fields = {"order_id": {"type": "string"}, "amount": {"type": "integer", "minimum": 1},
              "currency": {"type": "string", "enum": ["CRC", "USD"]}, "sku": {"type": "string"},
              "quantity": {"type": "integer", "minimum": 1}}
    selected = {"orders": tuple(fields), "payments": ("order_id", "amount", "currency"),
                "inventory": ("order_id", "sku", "quantity")}[service]
    error = object_schema({"error_code": {"type": "string"}, "message": {"type": "string"}})
    id_field, status = {"orders": ("order_id", "confirmed"), "payments": ("payment_id", "authorized"),
                        "inventory": ("reservation_id", "reserved")}[service]
    responses = {"201": object_schema({id_field: {"type": "string"}, "status": {"type": "string", "enum": [status]}}),
                 "422": error}
    if service == "orders":
        responses["502"] = object_schema({"order_id": {"type": "string"}, "status": {"type": "string", "enum": ["failed"]},
                                          "error_code": {"type": "string"}})
    if service == "inventory":
        responses["409"] = error
    return {"openapi": "3.0.3", "info": {"title": f"Bundled {service} sandbox", "version": "1"},
            "paths": {PATHS[service]: {"post": {
                "operationId": {"orders": "createOrder", "payments": "authorizePayment", "inventory": "reserveInventory"}[service],
                "requestBody": {"required": True, "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Input"}}}},
                "responses": {code: {"description": f"Sandbox HTTP {code}", "content": {"application/json": {"schema": schema}}}
                              for code, schema in responses.items()}}}},
            "components": {"schemas": {"Input": object_schema({key: fields[key] for key in selected})}}}


def workflow() -> dict[str, Any]:
    return {"schema_version": "1.0", "workflow_id": "checkout", "environment": "demo", "steps": [
        {"id": step, "service": service, "method": "POST", "path": PATHS[service]}
        for step, service in (("order", "orders"), ("pay", "payments"), ("reserve", "inventory"))],
        "dependencies": [{"from": "order", "to": "pay", "when": "always"},
                         {"from": "pay", "to": "reserve", "when": "source_response_2xx"}]}
