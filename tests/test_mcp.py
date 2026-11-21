import subprocess
import sys
import json
from pathlib import Path
import pytest


@pytest.mark.mcp
def test_actual_official_sdk_stdio_round_trip():
    root = Path(__file__).resolve().parents[1]
    run = subprocess.run([sys.executable, "scripts/mcp_smoke.py"], cwd=root, capture_output=True, text=True, timeout=40)
    assert run.returncode == 0, run.stderr
    result = json.loads(run.stdout)
    assert result["status"] == "PASS" and result["mcp_version"] == "2.3.0"
    assert result["round_trip"] == {"received": 41, "incremented": 42}
    assert result["invalid_input_rejected"]
