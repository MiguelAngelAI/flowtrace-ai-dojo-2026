"""Saved synthetic T03 observations for browser intake; no service execution."""
import importlib.util
import json
from pathlib import Path
spec=importlib.util.spec_from_file_location("t03_fixtures", "tests/test_transactions.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
root=Path("artifacts/t05/fixtures")
for name in ("D01", "D02", "unknown", "hostile"):
    rows=m.scenario(name=="D02") if name in ("D01","D02") else [m.observation("payments","p")]
    if name=="unknown":rows[0]["record"]["http"]["request"]["body"]={"state":"not_captured"}
    if name=="hostile":
        rows[0]["record"]["trace_id"]='<img src=x onerror="window.injected=1">'
        rows[0]["record"]["http"]["path"]='/<svg onload="window.injected=1">'
        rows[0]["record"]["http"]["request"]["body"]["value"]["note"]='<script>window.injected=1</script>'
    folder=root/name;folder.mkdir(parents=True,exist_ok=True)
    for service in ("orders","payments","inventory"):
        records=[r["record"] for r in rows if r["service"]==service]
        if records:
            suffix="jsonl" if name=="D01" else "json"
            content="\n".join(json.dumps(r) for r in records) if suffix=="jsonl" else json.dumps(records)
            (folder/f"{service}.events.{suffix}").write_text(content,encoding="utf-8",newline="\n")
        (folder/f"{service}.openapi.json").write_text(json.dumps(m.contract(service)),encoding="utf-8")
    if name in ("D01","D02"):(folder/"checkout.workflow.json").write_text(json.dumps(m.workflow()),encoding="utf-8")
print("Saved synthetic browser fixtures generated; no service execution.")
