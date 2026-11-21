"""One fixed synthetic bundle. No filesystem/URL import and no target execution."""
import uuid
from flowtrace.adapters.evidence import canonical
from flowtrace.adapters.intake import prepare_source
from flowtrace.adapters.sqlite import utcnow
from flowtrace.domain.intake import FileEntry, IntakeError

def load_demo(store, bundle_id):
    if bundle_id != "foundation-demo":raise IntakeError("NOT_FOUND",404)
    with store.connection(write=True) as db:
        db.execute("CREATE TABLE IF NOT EXISTS bundles (id TEXT PRIMARY KEY, case_id TEXT NOT NULL REFERENCES investigations(id))")
        row=db.execute("SELECT case_id FROM bundles WHERE id=?",(bundle_id,)).fetchone()
        if row:return row[0]
        case=uuid.uuid4().hex
        event={"event_type":"request","direction":"request","trace_id":"synthetic-trace","request_id":"synthetic-request","http":{"method":"POST","path":"/payments","request":{"body":{"state":"present","media_type":"application/json","value":{"amount":1}}}}}
        contract={"openapi":"3.0.3","info":{"title":"Synthetic foundation","version":"1"},"paths":{"/payments":{"post":{"requestBody":{"required":True,"content":{"application/json":{"schema":{"type":"object","properties":{"amount":{"type":"integer"},"currency":{"type":"string"}},"required":["amount","currency"]}}}},"responses":{"201":{"description":"Synthetic success"}}}}}}
        sources=[]
        for key,kind,data in (("events","events_json",[event]),("contract","openapi_json",contract)):
            entry=FileEntry(upload_id=key,kind=kind,service="payments",environment="demo",api_version="1")
            source=prepare_source(case,entry,key+".json",canonical(data));source["revision_added"]=1;sources.append(source)
        db.execute("INSERT INTO investigations VALUES (?,?,?,?,?)",(case,"Synthetic foundation demo",None,utcnow(),0))
        store.write_snapshot(db,case,0,{"sources":[],"selections":[]})
        store.write_snapshot(db,case,1,{"sources":sorted(sources,key=lambda s:s["id"]),"selections":[{"binding":["payments","demo","1"],"source_id":sources[1]["id"],"mode":"automatic"}]})
        db.execute("INSERT INTO bundles VALUES (?,?)",(bundle_id,case))
        return case

def delete_case(store,case_id):
    with store.connection(write=True) as db:
        store.read(case_id,db=db)
        # Explicit whole-case deletion is the only exception to revision retention.
        db.execute("DROP TRIGGER immutable_revision_delete")
        db.execute("DELETE FROM revisions WHERE investigation_id=?",(case_id,))
        if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='bundles'").fetchone():
            db.execute("DELETE FROM bundles WHERE case_id=?",(case_id,))
        db.execute("DELETE FROM investigations WHERE id=?",(case_id,))
        db.execute("CREATE TRIGGER immutable_revision_delete BEFORE DELETE ON revisions BEGIN SELECT RAISE(ABORT, 'immutable revision'); END")
