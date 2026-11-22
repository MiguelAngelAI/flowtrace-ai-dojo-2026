"""T04 actual REST/stdio round trips on the fixed loopback test backend."""
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import time
import anyio
import pytest
from jsonschema import Draft202012Validator
from mcp import Client
from mcp.client.stdio import StdioServerParameters
from flowtrace.api.app import create_app
from flowtrace.mcp.server import Backend
from flowtrace.domain.transport import LoadRequest
from test_intake import call,TOKEN,imported,manifest,CONTRACT,event
from flowtrace.adapters.evidence import canonical
from flowtrace.domain.intake import CreateCase

def test_bundle_atomic_idempotent_restart_delete(tmp_path):
    db=tmp_path/'api.sqlite3';app=create_app(db,token=TOKEN)
    status,first=call(app,'POST','/api/v1/bundles/foundation-demo/load')
    assert status==200
    cid=first['investigation_id'];rev=first['revision']
    assert rev==1 and first['data']['transactions']['transactions']
    assert call(create_app(db,token=TOKEN),'POST','/api/v1/bundles/foundation-demo/load')[1]['data']==first['data']
    assert call(app,'DELETE',f'/api/v1/investigations/{cid}')[0]==200
    assert call(app,'GET',f'/api/v1/investigations/{cid}')[0]==404
    assert call(app,'POST','/api/v1/bundles/foundation-demo/load')[1]['investigation_id']!=cid

@pytest.mark.parametrize('value',['../secret','C:/Users/private','https://example.invalid','file:///secret','unknown'])
def test_malicious_bundle_ids(tmp_path,value):
    app=create_app(tmp_path/'case.sqlite3',token=TOKEN)
    assert call(app,'POST',f'/api/v1/bundles/{value}/load')[0]==404

@pytest.mark.parametrize('data',[{}, {'bundle_id':'foundation-demo','investigation_id':'a'*32}, {'bundle_id':'foundation-demo','cursor':'abc'}, {'bundle_id':'../private'}])
def test_load_schema_constraints(data):
    with pytest.raises(ValueError):LoadRequest.model_validate_json(canonical(data))
    with pytest.raises(Exception):Draft202012Validator(LoadRequest.model_json_schema()).validate(data)

def test_transactions_cursor_kind_revision_and_tamper(tmp_path):
    app=create_app(tmp_path/'case.sqlite3',token=TOKEN);svc=app.state.service
    cid=svc.store.create(CreateCase(name='pages'))['id']
    imported((svc,cid),canonical([event(trace_id='a'),event(trace_id='b'),event(trace_id='c')]))
    base=f'/api/v1/investigations/{cid}'
    status,data=call(app,'GET',base+'/transactions?revision=1&limit=1')
    assert status==200;cursor=data['data']['next_cursor'];assert cursor
    assert call(app,'GET',base+'/transactions?revision=1&limit=1&cursor='+cursor)[0]==200
    assert call(app,'GET',base+'/operations?revision=1&cursor='+cursor)[0]==400
    imported((svc,cid),canonical([event(trace_id='d')]),base=1)
    assert call(app,'GET',base+'/transactions?revision=2&cursor='+cursor)[0]==400
    assert call(app,'GET',base+'/transactions?revision=1&cursor=broken')[0]==400

@pytest.mark.parametrize('url',['https://127.0.0.1:8000','http://localhost:8000','http://127.0.0.1:9000','http://evil.invalid','file:///private'])
def test_backend_destination_fixed(url):
    with pytest.raises(ValueError):Backend(url,TOKEN)

@pytest.mark.mcp
def test_actual_sdk_tools_rest_parity_and_protocol(tmp_path):
    # No arbitrary destination, proxies or production traffic. Refuse occupied port.
    with socket.socket() as probe:probe.bind(('127.0.0.1',8000))
    env=os.environ.copy();env.update(FLOWTRACE_LOCAL_TOKEN=TOKEN,FLOWTRACE_BACKEND_URL='http://127.0.0.1:8000',T04_DB=str(tmp_path/'network.sqlite3'))
    code="import os,uvicorn;from flowtrace.api.app import create_app;uvicorn.run(create_app(os.environ['T04_DB'],token=os.environ['FLOWTRACE_LOCAL_TOKEN']),host='127.0.0.1',port=8000,access_log=False,log_level='critical')"
    backend=subprocess.Popen([sys.executable,'-c',code],env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    rest=Backend(env['FLOWTRACE_BACKEND_URL'],TOKEN)
    try:
        for _ in range(100):
            if rest.request('GET','/api/v1/investigations/'+'0'*32).error=='NOT_FOUND':break
            assert backend.poll() is None
            time.sleep(.05)
        else:pytest.fail('Backend did not become ready')
        async def session(token):
            local=env|{'FLOWTRACE_LOCAL_TOKEN':token}
            with anyio.fail_after(40):
                async with Client(StdioServerParameters(command=sys.executable,args=['-m','flowtrace.mcp.server'],env=local),read_timeout_seconds=15) as client:
                    tools={t.name:t for t in (await client.list_tools()).tools}
                    assert set(tools)=={'load_investigation','investigate_failure','get_evidence'}
                    for t in tools.values():
                        Draft202012Validator.check_schema(t.input_schema);Draft202012Validator.check_schema(t.output_schema)
                    async def invoke(name,request):
                        args={'request':request};Draft202012Validator(tools[name].input_schema).validate(args)
                        r=await client.call_tool(name,args);assert not r.is_error
                        Draft202012Validator(tools[name].output_schema).validate(r.structured_content)
                        return r.structured_content
                    loaded=await invoke('load_investigation',{'bundle_id':'foundation-demo'})
                    if token!=TOKEN:
                        assert loaded['error']=='FORBIDDEN';return
                    direct=rest.request('POST','/api/v1/bundles/foundation-demo/load').model_dump(mode='json')
                    assert loaded['data']==direct['data']
                    cid,rev=loaded['investigation_id'],loaded['revision']
                    selected=loaded['data']['transactions']['transactions'][0]['selector']
                    request={'investigation_id':cid,'revision':rev,'selector':selected}
                    analysis=await invoke('investigate_failure',request)
                    expected=rest.request('POST',f'/api/v1/investigations/{cid}/analyses',{'revision':rev,'selector':selected})
                    assert analysis['data']==expected.data and analysis['data']['findings']
                    from flowtrace.domain.transactions import AnalysisResult
                    Draft202012Validator(AnalysisResult.model_json_schema()).validate(analysis['data'])
                    paged=await invoke('load_investigation',{'investigation_id':cid,'revision':rev,'catalog':'transactions','limit':1})
                    assert paged['data']==rest.request('GET',f'/api/v1/investigations/{cid}/transactions?revision={rev}&limit=1').data
                    ids=[r['evidence_id'] for r in analysis['data']['evidence']]
                    evidence=await invoke('get_evidence',{'investigation_id':cid,'revision':rev,'evidence_ids':ids})
                    from urllib.parse import urlencode
                    query=urlencode({'revision':rev,'evidence_ids':ids},doseq=True)
                    assert evidence['data']==rest.request('GET',f'/api/v1/investigations/{cid}/evidence?'+query).data
                    assert len(evidence['data']['evidence'])==len(ids)
                    other=rest.request('POST','/api/v1/investigations',{'name':'other'}).investigation_id
                    for target,version,refs in [(other,0,ids),(cid,rev,['unknown']),(cid,0,ids)]:
                        result=await invoke('get_evidence',{'investigation_id':target,'revision':version,'evidence_ids':refs})
                        assert result['error']=='NOT_FOUND'
                    assert (await invoke('load_investigation',{'investigation_id':'0'*32}))['error']=='NOT_FOUND'
                    assert (await invoke('load_investigation',{'investigation_id':cid,'revision':rev,'catalog':'transactions','cursor':'invalid'}))['error']=='INVALID_INPUT'
                    bad=await client.call_tool('load_investigation',{'request':{'bundle_id':'../secret'}});assert bad.is_error
                    secret_bad=await client.call_tool('load_investigation',{'request':{'bundle_id':'token=SYNTHETIC_MCP_SECRET'}})
                    assert secret_bad.is_error and 'SYNTHETIC_MCP_SECRET' not in str(secret_bad)
                    backend.terminate();backend.wait(timeout=10)
                    assert (await invoke('load_investigation',{'investigation_id':cid}))['error']=='BACKEND_UNAVAILABLE'
                    out=Path('artifacts/t04');out.mkdir(parents=True,exist_ok=True)
                    (out/'sdk-results.json').write_text(json.dumps({'status':'PASS','protocol':client.protocol_version,'tools':sorted(tools),'parity':True,'evidence_count':len(ids),'authentication':True,'isolation':True,'backend_down':True},indent=2))
                    (out/'sdk-schemas.json').write_text(json.dumps({n:{'input':t.input_schema,'output':t.output_schema} for n,t in tools.items()},indent=2))
        anyio.run(session,'incorrect-but-long-enough-synthetic-token')
        anyio.run(session,TOKEN)
        # Independently inspect actual server stdout: initialize reply is JSON-RPC only.
        raw=subprocess.Popen([sys.executable,'-m','flowtrace.mcp.server'],env=env,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
        try:
            message={'jsonrpc':'2.0','id':1,'method':'initialize','params':{'protocolVersion':'2026-07-28','capabilities':{},'clientInfo':{'name':'purity-test','version':'1'}}}
            stdout,stderr=raw.communicate(json.dumps(message)+'\n',timeout=15)
            lines=stdout.splitlines();assert lines
            assert all(json.loads(line)['jsonrpc']=='2.0' for line in lines)
            assert TOKEN not in stdout+stderr
        finally:
            if raw.poll() is None:raw.kill();raw.wait()
    finally:
        if backend.poll() is None:backend.terminate();backend.wait(timeout=10)
        stdout,stderr=backend.communicate(timeout=10)
        assert TOKEN.encode() not in stdout+stderr

def test_bundle_failed_write_rolls_back_everything(tmp_path,monkeypatch):
    from flowtrace.application.bundles import load_demo
    app=create_app(tmp_path/'rollback.sqlite3',token=TOKEN);store=app.state.service.store
    original=store.write_snapshot
    def fail(*args):
        original(*args)
        raise RuntimeError('synthetic failure')
    monkeypatch.setattr(store,'write_snapshot',fail)
    with pytest.raises(RuntimeError):load_demo(store,'foundation-demo')
    with store.connection() as db:
        assert db.execute('SELECT count(*) FROM investigations').fetchone()[0]==0
        assert db.execute('SELECT count(*) FROM revisions').fetchone()[0]==0

def test_delete_preserves_other_cases_and_revision_guards(tmp_path):
    import sqlite3
    app=create_app(tmp_path/'delete.sqlite3',token=TOKEN);svc=app.state.service
    a=svc.store.create(CreateCase(name='a'))['id'];b=svc.store.create(CreateCase(name='b'))['id']
    imported((svc,a));imported((svc,b))
    assert call(app,'DELETE',f'/api/v1/investigations/{a}',auth=False)[0]==403
    assert call(app,'DELETE',f'/api/v1/investigations/{a}')[0]==200
    assert svc.get_case(b,1)['revision']==1
    with svc.store.connection() as db:
        with pytest.raises(sqlite3.IntegrityError):db.execute('DELETE FROM revisions WHERE investigation_id=?',(b,))
