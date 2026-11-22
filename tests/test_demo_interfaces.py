"""Real SDK subprocess against freshly executed T06 cases on fixed loopback."""
import json
import os
from pathlib import Path
import secrets
import socket
import subprocess
import sys
import time

import anyio
from jsonschema import Draft202012Validator
from mcp import Client
from mcp.client.stdio import StdioServerParameters
import pytest

from flowtrace.mcp.server import Backend
from flowtrace.demo.sandbox import digest, now


@pytest.mark.mcp
def test_executed_cases_through_actual_mcp_sdk():
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 8000))
    token = secrets.token_hex(32)
    env = os.environ.copy() | {"FLOWTRACE_E2E_TOKEN": token, "FLOWTRACE_LOCAL_TOKEN": token,
                              "FLOWTRACE_BACKEND_URL": "http://127.0.0.1:8000"}
    server = subprocess.Popen([sys.executable, "scripts/t06_browser_backend.py"], env=env,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    backend = Backend("http://127.0.0.1:8000", token)
    try:
        for _ in range(200):
            if backend.request("GET", "/api/v1/investigations/" + "0" * 32).error == "NOT_FOUND":
                break
            assert server.poll() is None, "T06 test backend exited"
            time.sleep(.05)
        else:
            pytest.fail("T06 test backend did not become ready")
        index = json.loads(Path("artifacts/t06-browser/current.json").read_bytes())
        report = index["report"]
        assert report["exit_status"] == 0
        results = []
        async def check():
            with anyio.fail_after(45):
                async with Client(StdioServerParameters(command=sys.executable, args=["-m", "flowtrace.mcp.server"], env=env),
                                  read_timeout_seconds=15) as client:
                    tools = {tool.name: tool for tool in (await client.list_tools()).tools}
                    assert set(tools) == {"load_investigation", "investigate_failure", "get_evidence"}
                    async def invoke(name, request):
                        args = {"request": request}
                        Draft202012Validator(tools[name].input_schema).validate(args)
                        result = await client.call_tool(name, args)
                        assert not result.is_error
                        Draft202012Validator(tools[name].output_schema).validate(result.structured_content)
                        assert result.structured_content["error"] is None
                        return result.structured_content
                    for entry in report["runs"]:
                        expected = entry["investigation"]
                        cid, rev = expected["investigation_id"], expected["revision"]
                        loaded = await invoke("load_investigation", {"investigation_id": cid, "revision": rev})
                        assert loaded["data"] == backend.request("GET", f"/api/v1/investigations/{cid}?revision={rev}").data
                        selected = {"investigation_id": cid, "revision": rev, "selector": expected["selector"]}
                        analysis = await invoke("investigate_failure", selected)
                        assert analysis["data"] == expected["analysis"]
                        ids = [ref["evidence_id"] for ref in analysis["data"]["evidence"]]
                        evidence = await invoke("get_evidence", {"investigation_id": cid, "revision": rev, "evidence_ids": ids})
                        assert evidence["data"]["evidence"] == expected["evidence"]
                        assert all(f["verification"]["status"] == "not_tested" for f in analysis["data"]["findings"])
                        results.append({"scenario": entry["scenario"], "investigation_id": cid, "revision": rev,
                            "analysis_id": analysis["data"]["analysis_id"], "evidence_count": len(ids), "parity": True})
                    path = Path("artifacts/t06-mcp")
                    path.mkdir(exist_ok=True)
                    (path / "sdk-results.json").write_text(json.dumps({"executed_at": now(), "status": "PASS", "sdk": "2.3.0",
                        "protocol": client.protocol_version, "tools": sorted(tools), "cases": results,
                        "execution_directory": index["directory"], "execution_report_sha256": digest(
                            (Path("artifacts/t06-browser") / index["directory"] / "run-report.json").read_bytes())}, indent=2), encoding="utf-8", newline="\n")
        anyio.run(check)
    finally:
        if server.poll() is None:
            server.terminate()
        stdout, stderr = server.communicate(timeout=10)
        assert token.encode() not in stdout + stderr
