"""Normal REST intake and executed assertion collection; no SQLite access."""
from typing import Any
import httpx2 as httpx

from .contracts import PATHS, contract, workflow
from .sandbox import Execution, canonical, digest


def bundle(run: Execution) -> tuple[dict[str, Any], dict[str, tuple[str, bytes, str]]]:
    entries, uploads = [], {}
    for service in PATHS:
        rows = [item["record"] for item in run.events if item["service"] == service]
        if rows:
            uid = service + "_events"
            # Exercise both supported encodings with the actual captured records.
            kind = "events_json" if run.corrected else "events_jsonl"
            data = canonical(rows) if run.corrected else b"\n".join(canonical(row) for row in rows) + b"\n"
            entries.append(dict(upload_id=uid, kind=kind, service=service, environment="demo", api_version="1"))
            uploads[uid] = (service + (".events.json" if run.corrected else ".events.jsonl"), data, "application/json")
        uid = service + "_contract"
        entries.append(dict(upload_id=uid, kind="openapi_json", service=service, environment="demo", api_version="1"))
        uploads[uid] = (service + ".openapi.json", canonical(contract(service)), "application/json")
    entries.append(dict(upload_id="workflow", kind="workflow_json"))
    uploads["workflow"] = ("checkout.workflow.json", canonical(workflow()), "application/json")
    return {"schema_version": "1.0", "mapping_profile": "flowtrace-v1", "base_revision": 0, "files": entries}, uploads


def checked(response: httpx.Response) -> dict[str, Any]:
    if not response.is_success:
        # Do not echo a URL, credential, raw input or backend response in exceptions.
        raise RuntimeError(f"Demo REST request failed (HTTP {response.status_code})")
    result = response.json()
    if result.get("error") is not None or result.get("data") is None:
        raise RuntimeError("Demo REST envelope reported failure")
    return result


async def import_run(client: httpx.AsyncClient, run: Execution) -> dict[str, Any]:
    if not run.passed:
        raise ValueError("Execution assertions failed; cannot publish a passing demo report")
    created = checked(await client.post("/api/v1/investigations", json={"name": f"T06 {'D02 corrected' if run.corrected else 'D01 failing'} execution",
        "description": "Actual bundled sandbox HTTP capture. Fix verification remains external to imported analysis."}))
    cid = created["investigation_id"]
    manifest, uploads = bundle(run)
    result = checked(await client.post(f"/api/v1/investigations/{cid}/imports", data={"manifest": canonical(manifest).decode()}, files=uploads))
    revision = result["revision"]
    selector = {"environment": "demo", "identifier_namespace": "trace_id", "identifier_value": run.trace_id}
    analysis = checked(await client.post(f"/api/v1/investigations/{cid}/analyses", json={"revision": revision, "selector": selector}))["data"]
    evidence: list[dict[str, Any]] = []
    refs = analysis["evidence"]
    for offset in range(0, len(refs), 50):
        params = [("revision", str(revision))] + [("evidence_ids", ref["evidence_id"]) for ref in refs[offset:offset + 50]]
        evidence.extend(checked(await client.get(f"/api/v1/investigations/{cid}/evidence", params=params))["data"]["evidence"])
    by_id = {item["reference"]["evidence_id"]: item for item in evidence}
    sources = {s["id"]: s for s in result["data"]["sources"]}
    upload_hashes = {filename: digest(data) for filename, data, _ in uploads.values()}
    violations = [f for f in analysis["findings"] if f["category"] == "contract_violation"]
    all_ids = set(by_id)
    nodes = {node["id"]: node for node in analysis["graph"]["nodes"]}
    edges = analysis["graph"]["edges"]
    actual_edges = {(nodes[edge["source"]]["service"], nodes[edge["target"]]["service"], edge["relation"]) for edge in edges}
    expected_edges = {("orders", "orders", "request_response"), ("payments", "payments", "request_response"),
                      ("orders", "payments", "parent_call")}
    if run.corrected:
        expected_edges |= {("inventory", "inventory", "request_response"), ("orders", "inventory", "parent_call")}
    captured_records = {canonical(item["record"]) for item in run.events}
    assertions = {
        "import_no_rejections": result["data"]["rejected"] == 0,
        "revision_one": revision == 1,
        "event_count": len(analysis["event_ids"]) == len(run.events),
        "source_hashes": all(s["original_sha256"] == upload_hashes[s["display_name"]] for s in sources.values()),
        "references_resolve": len(by_id) == len(refs) and all(by_id[r["evidence_id"]]["reference"] == r for r in refs),
        "excerpt_hashes": all(digest(canonical(item["excerpt"])) == item["reference"]["excerpt_sha256"] for item in evidence),
        "source_revision_scope": all(r["investigation_id"] == cid and r["revision"] == revision and
            r["source_sha256"] == sources[r["source_id"]]["sanitized_sha256"] for r in refs),
        "graph_nodes_real": len(analysis["graph"]["nodes"]) == len(run.events) and all(
            node["event_ids"] and set(node["event_ids"]) <= set(analysis["event_ids"]) and node["evidence_ids"] and
            set(node["evidence_ids"]) <= all_ids for node in analysis["graph"]["nodes"]),
        "graph_edges_cited": all(set(edge["supporting_evidence_ids"]) <= all_ids for edge in analysis["graph"]["edges"]),
        "graph_exact_relationships": actual_edges == expected_edges and len(edges) == len(expected_edges) and all(edge["certainty"] == "confirmed" for edge in edges),
        "graph_source_records_captured": all(canonical(by_id[eid]["excerpt"]) in captured_records for node in nodes.values() for eid in node["evidence_ids"]),
        "findings_cited": all(set(f["observation_evidence_ids"] + f["expectation_evidence_ids"]) <= all_ids for f in analysis["findings"]),
        "no_trusted_imported_verification": all(f["verification"] == {"status": "not_tested", "scope": "schema_only"} for f in analysis["findings"]),
        "no_inventory_missing_failure": not any(f["rule_id"] == "WORKFLOW_EXPECTED_BUT_NOT_OBSERVED" for f in analysis["findings"]),
    }
    if run.corrected:
        assertions["no_contract_violations"] = not violations
        assertions["workflow_observed"] = len(analysis["workflow"]) == 3 and all(s["status"] == "observed" for s in analysis["workflow"])
        assertions["supported_checks_outcome"] = analysis["outcome"] == "no_issues_in_supported_checks"
    else:
        assertions["one_missing_currency"] = len(violations) == 1 and violations[0]["rule_id"] == "REQ_REQUIRED_FIELD" and violations[0]["contract_detail"]["instance_pointer"] == "/currency"
        assertions["inventory_not_applicable"] = any(s["step_id"] == "reserve" and s["status"] == "not_applicable" for s in analysis["workflow"])
        assertions["inventory_not_observed"] = all(n["service"] != "inventory" for n in analysis["graph"]["nodes"])
        assertions["payment_observation_and_expectation"] = len(violations) == 1 and bool(violations[0]["observation_evidence_ids"]) and bool(violations[0]["expectation_evidence_ids"]) and all(
            sources[by_id[eid]["reference"]["source_id"]]["service"] == "payments"
            for eid in violations[0]["observation_evidence_ids"] + violations[0]["expectation_evidence_ids"])
        assertions["exact_required_pointer"] = len(violations) == 1 and violations[0]["contract_detail"]["schema_pointer"] == "/components/schemas/Input/required/2"
    return {"investigation_id": cid, "revision": revision, "selector": selector, "import": result["data"],
            "analysis": analysis, "evidence": evidence, "assertions": assertions, "upload_sha256": upload_hashes}
