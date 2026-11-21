"""Disposable fixed-local browser-test server. Never uses the operator database."""
import os
import tempfile
from pathlib import Path
import uvicorn
from flowtrace.api.app import create_app
if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="flowtrace-t05-") as directory:
        app = create_app(Path(directory) / "test.sqlite3", token=os.environ["FLOWTRACE_E2E_TOKEN"])
        uvicorn.run(app, host="127.0.0.1", port=8000, access_log=False, log_level="critical")
