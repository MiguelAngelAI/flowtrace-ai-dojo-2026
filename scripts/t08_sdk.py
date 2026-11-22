"""Actual official SDK calls for the same freshly recorded cases."""
import json,os,sys,re
from pathlib import Path
import anyio
from jsonschema import Draft202012Validator
from mcp import Client
from mcp.client.stdio import StdioServerParameters
from flowtrace.mcp.server import Backend
from flowtrace.demo.sandbox import now

async def main():
    root=Path(__file__).resolve().parents[1];name=os.environ["FLOWTRACE_T08_RUN"]
    if name not in ("run-1","run-2"):raise SystemExit("Invalid rehearsal name")
    session=os.environ.get("FLOWTRACE_T08_SESSION","")
    if session and not re.fullmatch(r"[a-z0-9-]{1,48}",session):raise SystemExit("Invalid capture session")
    output=root/"artifacts/t08/captures"/session/name;index=json.loads((output/"current.json").read_bytes())
    token=os.environ["FLOWTRACE_E2E_TOKEN"];backend=Backend("http://127.0.0.1:8000",token)
    env=os.environ.copy()|{"FLOWTRACE_LOCAL_TOKEN":token,"FLOWTRACE_BACKEND_URL":"http://127.0.0.1:8000"}
    started=now();cases=[]
    with anyio.fail_after(45):
        async with Client(StdioServerParameters(command=sys.executable,args=["-m","flowtrace.mcp.server"],env=env),read_timeout_seconds=15) as client:
            tools={t.name:t for t in (await client.list_tools()).tools};assert set(tools)=={"load_investigation","investigate_failure","get_evidence"}
            async def call(name,request):
                args={"request":request};Draft202012Validator(tools[name].input_schema).validate(args)
                result=await client.call_tool(name,args);assert not result.is_error
                Draft202012Validator(tools[name].output_schema).validate(result.structured_content)
                assert result.structured_content["error"] is None
                return result.structured_content["data"]
            for entry in index["report"]["runs"]:
                actual=entry["investigation"];cid=actual["investigation_id"];revision=actual["revision"]
                loaded=await call("load_investigation",{"investigation_id":cid,"revision":revision})
                assert loaded==backend.request("GET",f"/api/v1/investigations/{cid}?revision={revision}").data
                analysis=await call("investigate_failure",{"investigation_id":cid,"revision":revision,"selector":actual["selector"]})
                assert analysis==actual["analysis"]
                ids=[r["evidence_id"] for r in analysis["evidence"]]
                evidence=await call("get_evidence",{"investigation_id":cid,"revision":revision,"evidence_ids":ids})
                assert evidence["evidence"]==actual["evidence"]
                cases.append({"scenario":entry["scenario"],"case":cid,"revision":revision,"analysis_id":analysis["analysis_id"],"evidence_count":len(ids),"parity":True})
            unknown=index["uncertainty"]
            result=await call("investigate_failure",{k:unknown[k] for k in ("investigation_id","revision","selector","config")})
            assert result==unknown["analysis"] and not result["graph"]["edges"]
            summary={"status":"PASS","started_at":started,"finished_at":now(),"sdk":"2.3.0","protocol":client.protocol_version,"tools":sorted(tools),"cases":cases,"D06":{"case":unknown["investigation_id"],"confirmed_edges":0,"inferred_edges":0,"ambiguity":"multiple_business_candidates","source":"synthetic missing-ID control"}}
            (output/"sdk-results.json").write_text(json.dumps(summary,indent=2),encoding="utf-8")
            print(json.dumps(summary,indent=2))
if __name__=="__main__":anyio.run(main)
