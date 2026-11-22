"""Fresh synthetic T08 recording backend; no operator database or app changes."""
import asyncio, os, tempfile, importlib.util, re, hashlib, json
from pathlib import Path
import uvicorn
from flowtrace.api.app import create_app
from flowtrace.demo.run import execute_pair, write_json
from flowtrace.application.intake import IntakeService
from flowtrace.application.transactions import TransactionService
from flowtrace.adapters.sqlite import Store
from flowtrace.domain.intake import CreateCase

if __name__ == "__main__":
    root=Path(__file__).resolve().parents[1];os.chdir(root)
    verification=json.loads((root/"docs/evidence/T07_VERIFICATION.json").read_text(encoding="utf-8"))
    checked=0
    for path,expected in verification["tested_source_sha256"].items():
        if path.startswith(("backend/","web/app/","web/components/","web/lib/")) or path in ("pyproject.toml","requirements-win-py312.lock","web/package.json","web/package-lock.json"):
            if hashlib.sha256((root/path).read_bytes()).hexdigest()!=expected:
                raise SystemExit("Release source differs; refusing mislabeled recording")
            checked+=1
    name=os.environ["FLOWTRACE_T08_RUN"]
    if name not in ("run-1","run-2"):raise SystemExit("Only two bounded rehearsal names are supported")
    session=os.environ.get("FLOWTRACE_T08_SESSION","")
    if session and not re.fullmatch(r"[a-z0-9-]{1,48}",session):raise SystemExit("Invalid capture session")
    output=root/"artifacts/t08/captures"/session/name
    output.mkdir(parents=True,exist_ok=True)
    if (output/"execution").exists():raise SystemExit("Existing execution directory; select a new capture session")
    write_json(output/"source-verification.json",{"revision":"ed232255f09da83f684c8803f4bb862816e4443a","files_checked":checked,"matched":True})
    token=os.environ["FLOWTRACE_E2E_TOKEN"]
    with tempfile.TemporaryDirectory(prefix="flowtrace-t08-") as directory:
        db=Path(directory)/"rehearsal.sqlite3";app=create_app(db,token=token)
        report=asyncio.run(execute_pair(app,token,output/"execution",f"t08-{name}"))
        if report["exit_status"]:raise SystemExit(report["exit_status"])
        # Reuse event-branch synthetic builders, never an oracle or private prototype.
        spec=importlib.util.spec_from_file_location("t08_fixture_helpers",root/"tests/test_transactions.py")
        fixtures=importlib.util.module_from_spec(spec);spec.loader.exec_module(fixtures)
        intake=IntakeService(Store(db));service=TransactionService(intake)
        case=intake.store.create(CreateCase(name="D06 Missing identifiers - synthetic control"))["id"]
        setup=(intake,service,case)
        rows=[fixtures.observation("orders",str(i),trace=None) for i in range(2)]+[fixtures.observation("payments","p",trace=None)]
        revision=fixtures.load(setup,rows,flow=False)
        config=fixtures.candidate_config();selector=fixtures.selector("order-a","business:order")
        analysis=service.analyze(case,revision,selector,config)
        assert not analysis.graph.edges and any(u.reason=="multiple_business_candidates" for u in analysis.graph.unresolved_links)
        uncertainty={"investigation_id":case,"revision":revision,"selector":selector.model_dump(mode="json"),"config":config.model_dump(mode="json"),"analysis":analysis.model_dump(mode="json")}
        write_json(output/"current.json",{"run":name,"report":report,"uncertainty":uncertainty})
        for entry in report["runs"]:
            print(entry["scenario"],"case",entry["investigation"]["investigation_id"],"revision",entry["investigation"]["revision"],flush=True)
        print("D06 case",case,"revision",revision,flush=True)
        uvicorn.run(app,host="127.0.0.1",port=8000,access_log=False,log_level="critical")
