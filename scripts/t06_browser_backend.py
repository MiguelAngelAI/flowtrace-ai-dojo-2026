"""Fixed-local test server containing freshly executed T06 cases, never canned data."""
import asyncio
import os
from pathlib import Path
import tempfile
import uuid

import uvicorn
from flowtrace.api.app import create_app
from flowtrace.demo.run import execute_pair, write_json

if __name__ == "__main__":
    # No operator database; all DB writes belong to this disposable test server.
    token = os.environ["FLOWTRACE_E2E_TOKEN"]
    out = Path("artifacts/t06-browser") if Path("pyproject.toml").exists() else Path("../artifacts/t06-browser")
    run_id = "browser-" + uuid.uuid4().hex
    with tempfile.TemporaryDirectory(prefix="flowtrace-t06-") as directory:
        app = create_app(Path(directory) / "test.sqlite3", token=token)
        report = asyncio.run(execute_pair(app, token, out / run_id, run_id))
        if report["exit_status"]:
            raise SystemExit(report["exit_status"])
        # Index selects this actual startup; every older execution report is retained.
        write_json(out / "current.json", {"directory": run_id, "report": report})
        uvicorn.run(app, host="127.0.0.1", port=8000, access_log=False, log_level="critical")
