"""Inspect synthetic T01 controls; this does not execute a service or a fix."""
import json
from pathlib import Path
from flowtrace.adapters.evidence import JsonDocument
from flowtrace.application.analyze import analyze_operation


def main():
    root = Path(__file__).resolve().parents[1] / "tests" / "fixtures"
    def source(path, name):
        return JsonDocument(path.read_bytes(), name, "synthetic-case", 1, "payments", "demo")
    contract = source(root / "contracts/payments.openapi.json", "contract")
    for name in ("invalid", "valid", "unknown"):
        result = analyze_operation(source(root / "requests" / (name + ".json"), name), contract)
        print(json.dumps({"control": name, "outcome": result.outcome,
                          "findings": [{"rule": f.rule_id, "instance_pointer": f.instance_pointer,
                                        "schema_pointer": f.schema_pointer,
                                        "fix_verification": f.verification.status} for f in result.findings]}))


if __name__ == "__main__":
    main()
