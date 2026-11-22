"""Executed T06 services; these tests do not load saved fixture observations."""
import json
from copy import deepcopy

import asyncio
import socket
import httpx2 as httpx
import pytest

from flowtrace.demo.sandbox import Sandbox, SAMPLE_INPUT, CaptureTransport, digest
from flowtrace.demo.intake import import_run
from flowtrace.demo.run import execute_pair
from flowtrace.api.app import create_app
from test_intake import TOKEN


@pytest.fixture(scope="module")
def demo_loop():
    # Windows constructs its private wakeup socket before per-test network guards.
    # All demo execution runs AFTER conftest has forbidden every socket connect.
    with asyncio.Runner() as runner:
        runner.get_loop()
        yield runner


@pytest.fixture(autouse=True)
def forbid_other_network(monkeypatch):
    attempts = []
    def deny(*args, **kwargs):
        attempts.append(True)
        raise AssertionError("Demo attempted DNS or socket network access")
    for owner, name in ((socket, "getaddrinfo"), (socket.socket, "connect_ex"), (socket.socket, "sendto")):
        monkeypatch.setattr(owner, name, deny)
    yield
    assert not attempts


def test_actual_failure_and_correction(demo_loop):
    async def run():
        broken = await Sandbox(corrected=False).execute("d01-test")
        fixed = await Sandbox(corrected=True).execute("d02-test")
        assert broken.passed and fixed.passed
        assert len(broken.events) == 4 and len(fixed.events) == 6
        assert broken.response == {"order_id": "o-17", "status": "failed", "error_code": "PAYMENT_REJECTED"}
        assert fixed.response == {"order_id": "o-17", "status": "confirmed"}
        assert broken.events[0]["record"]["http"]["request"]["body"]["value"] == SAMPLE_INPUT
        payment = broken.events[1]["record"]["http"]["request"]["body"]["value"]
        assert payment == {"order_id": "o-17", "amount": 1250}
        assert fixed.events[1]["record"]["http"]["request"]["body"]["value"]["currency"] == "CRC"
        assert not broken.state_after["reservations"] and not broken.state_after["payments"]
        assert fixed.state_after["stock"]["SKU-DEMO-1"] == 9
        assert len(fixed.state_after["reservations"]) == len(fixed.state_after["payments"]) == 1
        assert {x["service"] for x in broken.events} == {"orders", "payments"}
        assert broken.trace_id != fixed.trace_id
    demo_loop.run(run())


@pytest.mark.parametrize("corrected", [False, True])
def test_reset_and_deterministic_rerun_without_network(corrected, demo_loop):
    async def run():
        sandbox = Sandbox(corrected=corrected)
        first = await sandbox.execute("repeat")
        sandbox.state["stock"]["SKU-DEMO-1"] = 0
        sandbox.state["payments"]["unrelated"] = "must reset"
        second = await sandbox.execute("repeat")
        assert first.passed and second.passed
        assert first.events == second.events and first.exchanges == second.exchanges
        assert first.state_before == second.state_before
        assert first.state_after == second.state_after
        assert first.started_at != second.started_at
        assert first.implementation_digests == second.implementation_digests
        renamed = await sandbox.execute("renamed")
        assert renamed.passed and renamed.response == first.response
        assert renamed.trace_id != first.trace_id
    demo_loop.run(run())


def test_corrected_input_cannot_correct_defective_code(demo_loop):
    async def run():
        result = await Sandbox(corrected=False).execute("input-only")
        assert SAMPLE_INPUT["currency"] == "CRC"
        assert result.status == 502
        assert result.report()["verification"]["status"] == "failed"
        assert result.passed  # The negative control behaved as asserted, not a fixed flow.
    demo_loop.run(run())


@pytest.mark.parametrize("corrected", [False, True])
def test_rest_import_provenance_and_untrusted_verification(tmp_path, corrected, demo_loop):
    async def run():
        app = create_app(tmp_path / "demo.sqlite3", token=TOKEN)
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://127.0.0.1:8000",
                                     headers={"Authorization": "Bearer " + TOKEN}, trust_env=False) as client:
            execution = await Sandbox(corrected=corrected).execute("rest-fixed" if corrected else "rest-broken")
            imported = await import_run(client, execution)
            assert all(imported["assertions"].values()), imported["assertions"]
            analysis = imported["analysis"]
            assert all(f["verification"]["status"] == "not_tested" for f in analysis["findings"])
            if not corrected:
                finding = next(f for f in analysis["findings"] if f["rule_id"] == "REQ_REQUIRED_FIELD")
                assert finding["contract_detail"]["instance_pointer"] == "/currency"
                assert finding["observation_evidence_ids"] and finding["expectation_evidence_ids"]
                assert next(s for s in analysis["workflow"] if s["step_id"] == "reserve")["status"] == "not_applicable"
            # An uploaded report is not a supported evidence kind or trusted run.
            cid = imported["investigation_id"]
            forged = deepcopy(execution.report())
            forged["verification"] = {"status": "passed", "scope": "integration_flow"}
            response = await client.post(f"/api/v1/investigations/{cid}/imports", data={"manifest": json.dumps({
                "base_revision": 1, "files": [{"upload_id": "report", "kind": "verification_report"}]})},
                files={"report": ("report.json", json.dumps(forged), "application/json")})
            assert response.status_code == 400
            latest = (await client.get(f"/api/v1/investigations/{cid}")).json()
            assert latest["revision"] == 1
            # Disguising the claim as an event does not grant verification either.
            response = await client.post(f"/api/v1/investigations/{cid}/imports", data={"manifest": json.dumps({
                "base_revision": 1, "files": [{"upload_id": "report", "kind": "events_json", "service": "payments", "environment": "demo", "api_version": "1"}]})},
                files={"report": ("report.json", json.dumps([{"event_type": "log", "verification": forged["verification"]}]), "application/json")})
            assert response.status_code == 200
            assert response.json()["data"]["rejected"] == 1
            analysis2 = (await client.post(f"/api/v1/investigations/{cid}/analyses", json={"revision": response.json()["revision"], "selector": imported["selector"]})).json()["data"]
            assert analysis2["event_ids"] == analysis["event_ids"]
            assert all(f["verification"]["status"] == "not_tested" for f in analysis2["findings"])
            assert (await client.post(f"/api/v1/investigations/{cid}/execute", json=forged)).status_code == 404
            other = (await client.post("/api/v1/investigations", json={"name": "other"})).json()["investigation_id"]
            evidence_id = analysis["evidence"][0]["evidence_id"]
            assert (await client.get(f"/api/v1/investigations/{other}/evidence", params={"revision": 0, "evidence_ids": evidence_id})).status_code == 404
    demo_loop.run(run())


@pytest.mark.parametrize("url", ["http://evil.invalid/payments", "http://127.0.0.1:8000/payments", "https://payments.sandbox/payments",
                                  "http://payments.sandbox/elsewhere", "http://payments.sandbox/payments?redirect=evil"])
def test_transport_has_no_external_or_arbitrary_destination(url, demo_loop):
    async def run():
        sandbox = Sandbox(corrected=True)
        async with httpx.AsyncClient(transport=CaptureTransport(sandbox, "payments", sandbox.apps["payments"]), trust_env=False) as client:
            with pytest.raises(ValueError, match="Only the bundled"):
                await client.post(url, json=SAMPLE_INPUT)
        assert not sandbox.events
    demo_loop.run(run())


def test_capture_wire_hashes_clock_and_explicit_parentage(demo_loop):
    async def run():
        execution = await Sandbox(corrected=True).execute("capture")
        assert [x["record"]["timestamp"] for x in execution.events] == [f"2026-11-20T15:00:00.0{i}0Z" for i in range(6)]
        orders = execution.events[0]["record"]
        for item in execution.exchanges:
            assert digest(item["request_body_utf8"].encode()) == item["request_sha256"]
            assert digest(item["response_body_utf8"].encode()) == item["response_sha256"]
            captured = [r["record"] for r in execution.events if r["service"] == item["service"]]
            assert captured[0]["http"]["request"]["body"]["value"] == json.loads(item["request_body_utf8"])
            assert captured[1]["http"]["response"]["body"]["value"] == json.loads(item["response_body_utf8"])
            assert captured[0]["http"]["request"]["body"]["media_type"] == item["request_content_type"] == "application/json"
            assert captured[1]["http"]["response"]["body"]["media_type"] == item["response_content_type"] == "application/json"
            if item["service"] != "orders":
                assert all(r["parent_span_id"] == orders["span_id"] and r["parent_request_id"] == orders["request_id"] for r in captured)
    demo_loop.run(run())


def test_report_artifacts_and_restart(tmp_path, demo_loop):
    async def run():
        db = tmp_path / "saved.sqlite3"
        output = tmp_path / "run"
        report = await execute_pair(create_app(db, token=TOKEN), TOKEN, output, "report")
        assert report["exit_status"] == 0 and all(report["assertions"].values())
        assert json.loads((output / "run-report.json").read_bytes()) == report
        for path, expected in report["artifact_sha256"].items():
            assert digest((output / path).read_bytes()) == expected
        assert TOKEN.encode() not in (output / "run-report.json").read_bytes()
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=create_app(db, token=TOKEN)), base_url="http://127.0.0.1:8000",
                                     headers={"Authorization": "Bearer " + TOKEN}, trust_env=False) as client:
            for record in report["runs"]:
                imported = record["investigation"]
                response = await client.post(f"/api/v1/investigations/{imported['investigation_id']}/analyses",
                    json={"revision": imported["revision"], "selector": imported["selector"]})
                assert response.status_code == 200 and response.json()["data"] == imported["analysis"]
        with pytest.raises(FileExistsError):
            await execute_pair(create_app(db, token=TOKEN), TOKEN, output, "report")
    demo_loop.run(run())


def test_failed_assertion_produces_failed_report(tmp_path, demo_loop, monkeypatch):
    original = Sandbox.call
    async def corrupt(self, service, payload, headers):
        result = await original(self, service, payload, headers)
        if service == "orders":
            self.state["stock"]["SKU-DEMO-1"] = -1
        return result
    monkeypatch.setattr(Sandbox, "call", corrupt)
    async def run():
        report = await execute_pair(create_app(tmp_path / "fail.sqlite3", token=TOKEN), TOKEN, tmp_path / "failure", "bad-state")
        assert report["exit_status"] == 1 and report["verification"]["status"] == "failed"
        assert not report["runs"][0]["execution"]["assertions"]["stock_effect"]
        assert "investigation" not in report["runs"][0]
        assert json.loads((tmp_path / "failure/run-report.json").read_bytes())["exit_status"] == 1
    demo_loop.run(run())
