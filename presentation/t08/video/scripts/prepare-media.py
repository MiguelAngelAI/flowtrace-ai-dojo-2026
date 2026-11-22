from pathlib import Path
import json,hashlib,shutil
project=Path(__file__).resolve().parents[1]
root=project.parents[2]
capture=root/'artifacts/t08/captures/final/run-1'
browser=json.loads((capture/'browser-results.json').read_text())
assert browser['status']=='PASS' and browser['revision']=='ed232255f09da83f684c8803f4bb862816e4443a'
report=json.loads((capture/'current.json').read_text())['report'];runs={r['scenario']:r for r in report['runs']}
assert runs['D01']['execution']['verification']['status']=='failed'
assert runs['D02']['execution']['verification']['status']=='passed'
assets=project/'public/captures';assets.mkdir(parents=True,exist_ok=True)
manifest={'revision':browser['revision'],'recording':'automated real browser captures, edited presentation','source_directory':'artifacts/t08/captures/final/run-1','images':{}}
for p in sorted(capture.glob('*.png')):
 shutil.copy2(p,assets/p.name);manifest['images'][p.name]=hashlib.sha256(p.read_bytes()).hexdigest()
manifest['current_index_sha256']=hashlib.sha256((capture/'current.json').read_bytes()).hexdigest()
(project/'asset-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
evidence={k:{'status':v['execution']['verification']['status'],'scope':v['execution']['verification']['scope'],'case_id':v['investigation']['investigation_id']} for k,v in runs.items()}
(project/'src/recorded-evidence.ts').write_text('export const recordedEvidence = '+json.dumps(evidence,indent=2)+' as const;\n',encoding='utf-8')
print('Copied',len(manifest['images']),'accepted captures; report fields asserted.')
