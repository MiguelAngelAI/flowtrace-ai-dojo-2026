"""Bounded T07 workload: three fresh 5000-event cases, one 20-event analysis each."""
import asyncio,json,time,tempfile,platform,os
from pathlib import Path
import httpx2 as httpx
from flowtrace.api.app import create_app
from flowtrace.demo.contracts import contract
from flowtrace.demo.sandbox import canonical

def records(transactions=250,pairs=10):
 rows=[]
 for t in range(transactions):
  for n in range(pairs):
   for direction in ('request','response'):
    body={'order_id':f'o-{t}','amount':1250,'currency':'CRC'} if direction=='request' else {'payment_id':f'p-{t}-{n}','status':'authorized'}
    rows.append({'event_type':direction,'direction':direction,'timestamp':'2026-11-20T15:00:00Z','trace_id':f'trace-{t}','span_id':f'span-{t}-{n}','request_id':f'request-{t}-{n}','parent_span_id':f'span-{t}-0' if n else None,'attempt':1,'http':{'method':'POST','path':'/payments',direction:{'body':{'state':'present','media_type':'application/json','value':body},**({'status':201} if direction=='response' else {})}}})
 return rows

def uploads(rows):
 manifest={'base_revision':0,'files':[{'upload_id':key,'kind':kind,'service':'payments','environment':'demo','api_version':'1'} for key,kind in [('events','events_jsonl'),('contract','openapi_json')]]}
 return manifest,{'events':('events.jsonl',b'\n'.join(canonical(row) for row in rows),'application/json'),'contract':('payments.json',canonical(contract('payments')),'application/json')}

async def main():
 import secrets
 token=secrets.token_hex(32);out=Path('artifacts/t07');out.mkdir(parents=True,exist_ok=True)
 raw=records();manifest,files=uploads(raw);assert len(raw)==5000 and sum(len(v[1]) for v in files.values())<10*1024*1024
 results=[]
 with tempfile.TemporaryDirectory(prefix='flowtrace-t07-') as folder:
  app=create_app(Path(folder)/'perf.sqlite3',token=token)
  async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app),base_url='http://127.0.0.1:8000',headers={'Authorization':'Bearer '+token},trust_env=False) as client:
   # Warm dependencies using a separate small real import and analysis.
   for iteration in range(4):
    cid=(await client.post('/api/v1/investigations',json={'name':'synthetic performance'})).json()['investigation_id']
    m,f=uploads(records(1,1)) if iteration==0 else (manifest,files)
    cpu=time.process_time();start=time.perf_counter()
    imported=await client.post(f'/api/v1/investigations/{cid}/imports',data={'manifest':json.dumps(m)},files=f);assert imported.status_code==200,imported.text
    split=time.perf_counter()
    analyzed=await client.post(f'/api/v1/investigations/{cid}/analyses',json={'revision':1,'selector':{'environment':'demo','identifier_namespace':'trace_id','identifier_value':'trace-0'}});assert analyzed.status_code==200,analyzed.text
    end=time.perf_counter();data=analyzed.json()['data'];assert len(data['graph']['nodes'])==(2 if iteration==0 else 20)
    assert not [f for f in data['findings'] if f['category']=='contract_violation']
    print('iteration',iteration,'seconds',end-start,flush=True)
    if iteration:results.append({'iteration':iteration,'import_seconds':split-start,'analysis_seconds':end-split,'total_seconds':end-start,'cpu_seconds':time.process_time()-cpu,'nodes':len(data['graph']['nodes']),'under_10_seconds':end-start<10})
   dbbytes=(Path(folder)/'perf.sqlite3').stat().st_size
 result={'environment':platform.platform(),'cpu_count':os.cpu_count(),'events':5000,'transactions':250,'events_per_transaction':20,'upload_bytes':sum(len(v[1]) for v in files.values()),'runs':results,'database_bytes_after_four_cases':dbbytes,'limitations':['Single warmed process; no concurrency/load test','No per-process memory sampling; CPU time and resulting database bytes recorded']}
 (out/'performance.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result,indent=2))
 m,f=uploads(records(1,100));(out/'graph-fixture.json').write_text(json.dumps({'manifest':m,'events':[json.loads(line) for line in f['events'][1].splitlines()],'contract':json.loads(f['contract'][1])}),encoding='utf-8')
 if not all(row['under_10_seconds'] for row in results):
  raise SystemExit('T07 import/analysis performance gate failed')
if __name__=='__main__':asyncio.run(main())
