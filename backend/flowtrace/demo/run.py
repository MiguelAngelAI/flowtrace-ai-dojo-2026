"""Run only the bundled synthetic sandbox; optionally serve its isolated cases."""
import argparse
import asyncio
from datetime import datetime
import os
from pathlib import Path
import re
import secrets
from typing import Any

import httpx2 as httpx

from flowtrace.api.app import create_app
from .intake import bundle, import_run
from .sandbox import CR, Sandbox, canonical, digest, now


def write_json(path: Path, value: Any) -> None:
    path.write_bytes(canonical(value) + b"\n")


async def execute_pair(app: Any, token: str, output: Path, run_id: str) -> dict[str, Any]:
    """Caller provides an unused output directory. Never accepts an execution report."""
    if not re.fullmatch(r"[a-z0-9-]{1,48}", run_id):
        raise ValueError("Invalid demo run identifier")
    output.mkdir(parents=True, exist_ok=False)
    started = now()
    records: list[dict[str, Any]] = []
    failure: str | None = None
    try:
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://127.0.0.1:8000",
                                     headers={"Authorization": "Bearer " + token}, trust_env=False, follow_redirects=False) as client:
            for label, corrected in (("D01", False), ("D02", True)):
                run = await Sandbox(corrected=corrected).execute(f"{run_id}-{label.lower()}")
                record = {"scenario": label, "execution": run.report()}
                records.append(record)
                folder = output / label
                folder.mkdir()
                manifest, uploads = bundle(run)
                write_json(folder / "manifest.json", manifest)
                for filename, data, _ in uploads.values():
                    (folder / filename).write_bytes(data)
                write_json(folder / "execution.json", run.report())
                record["investigation"] = await import_run(client, run)
                write_json(folder / "investigation.json", record["investigation"])
    except Exception as exc:
        # Preserve completed execution evidence on failure, without raw exception data.
        failure = type(exc).__name__
    assertions = {
        "two_executions": len(records) == 2,
        "execution_assertions": len(records) == 2 and all(r["execution"]["exit_status"] == 0 for r in records),
        "intake_assertions": len(records) == 2 and all(r.get("investigation", {}).get("assertions") and
            all(r["investigation"]["assertions"].values()) for r in records),
        "distinct_cases": len({r["investigation"]["investigation_id"] for r in records if "investigation" in r}) == 2,
        "distinct_runs": len({r["execution"]["run_id"] for r in records}) == 2,
        "distinct_traces": len({r["execution"]["trace_id"] for r in records}) == 2,
        "same_input": len(records) == 2 and len({r["execution"]["input_sha256"] for r in records}) == 1,
        "same_implementation": len(records) == 2 and records[0]["execution"]["implementation_digests"] == records[1]["execution"]["implementation_digests"],
        "reset_between_runs": len(records) == 2 and records[0]["execution"]["state_before"] == records[1]["execution"]["state_before"],
        "negative_control_failed": bool(records) and records[0]["execution"]["verification"]["status"] == "failed",
        "corrected_flow_passed": len(records) == 2 and records[1]["execution"]["verification"]["status"] == "passed",
    }
    passed = failure is None and all(assertions.values())
    files = {p.relative_to(output).as_posix(): digest(p.read_bytes()) for p in sorted(output.rglob("*")) if p.is_file()}
    report = {"schema_version": "t06-local-1", "run_id": run_id, "started_at": started, "finished_at": now(),
              "timezone": "America/Costa_Rica", "transport": "Actual HTTP requests to three in-process FastAPI ASGI apps; no service sockets",
              "assertions": assertions, "exit_status": 0 if passed else 1, "failure_type": failure, "runs": records,
              "artifact_sha256": files, "verification": {"status": "passed" if passed else "failed", "scope": "integration_flow"},
              "limitations": ["Local, unsigned execution record; re-execute to establish trust. Never import it as verification.",
                              "Only the bundled input, services and controlled mapping switch were exercised.",
                              "No external services, production fix or code patch was verified.",
                              "Imported UI/MCP analysis remains not_tested/schema_only.",
                              "Synthetic event clock starts 2026-11-20T15:00:00Z; actual execution time is recorded separately."]}
    write_json(output / "run-report.json", report)
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", default=datetime.now(CR).strftime("run-%Y%m%d-%H%M%S-%f"))
    parser.add_argument("--serve", action="store_true", help="Serve only the generated cases at 127.0.0.1:8000 after successful assertions")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9-]{1,48}", args.run_id):
        parser.error("run-id must contain 1-48 lowercase letters, digits or hyphens")
    if not Path("pyproject.toml").is_file() or not Path("PUBLIC_BASELINE.md").is_file():
        parser.error("Run from the competitive repository root")
    root = Path("artifacts/t06") / args.run_id
    if root.exists():
        parser.error("Run directory already exists; choose a new run-id. Nothing overwritten.")
    token = os.environ.get("FLOWTRACE_LOCAL_TOKEN") if args.serve else secrets.token_hex(32)
    if not token or len(token) < 32:
        parser.error("Set FLOWTRACE_LOCAL_TOKEN to a strong local session token before --serve")
    if args.serve:
        import socket
        with socket.socket() as probe:
            probe.bind(("127.0.0.1", 8000))
    # create_app owns SQLite. The harness imports solely through normal REST routes.
    root.mkdir(parents=True, exist_ok=False)
    app = create_app(root / "investigations.sqlite3", token=token)
    report = asyncio.run(execute_pair(app, token, root / "evidence", args.run_id))
    print(f"T06 assertions: {'PASS' if report['exit_status'] == 0 else 'FAIL'}; report: {root.as_posix()}/evidence/run-report.json")
    for entry in report["runs"]:
        if "investigation" in entry:
            item = entry["investigation"]
            print(f"{entry['scenario']}: case {item['investigation_id']}, revision {item['revision']}, trace {entry['execution']['trace_id']}")
    if report["exit_status"]:
        raise SystemExit(report["exit_status"])
    if args.serve:
        import uvicorn
        uvicorn.run(app, host="127.0.0.1", port=8000, access_log=False, log_level="warning")


if __name__ == "__main__":
    main()
