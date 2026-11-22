"""Official SDK adapter: fixed authenticated loopback HTTP, no engine/storage imports."""
import json
import os
import uuid
from urllib.request import Request, build_opener, ProxyHandler, HTTPRedirectHandler
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from mcp.server import MCPServer
from mcp.types import CallToolResult, TextContent
from flowtrace.domain.transport import Envelope, LoadRequest, InvestigateRequest, EvidenceRequest

class SafeMCPServer(MCPServer):
    async def call_tool(self, name, arguments, context=None):
        try:
            return await super().call_tool(name, arguments, context)
        except Exception:
            # SDK validation errors can contain rejected input. Never echo it.
            return CallToolResult(content=[TextContent(type="text", text="INVALID_INPUT_OR_TOOL_FAILURE")], is_error=True)


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):return None

class Backend:
    def __init__(self,url,token):
        if url!="http://127.0.0.1:8000" or len(token)<32 or not token.isascii():
            raise ValueError("Configure the fixed loopback backend and a strong local token")
        self.url,self.token=url,token
        self.opener=build_opener(ProxyHandler({}),NoRedirect())

    def request(self,method,path,data=None):
        req=Request(self.url+path,data=json.dumps(data).encode() if data is not None else None,method=method,
            headers={"Authorization":"Bearer "+self.token,"Content-Type":"application/json"})
        try:
            try:reply=self.opener.open(req,timeout=10)
            except HTTPError as error:reply=error
            with reply:
                raw=reply.read(32*1024*1024+1)
                if len(raw)>32*1024*1024:raise ValueError
                result=Envelope.model_validate_json(raw)
                return result
        except (OSError,ValueError,URLError):
            return Envelope(request_id=uuid.uuid4().hex,error="BACKEND_UNAVAILABLE")

def create_server(backend):
    server=SafeMCPServer("FlowTrace local investigation")
    @server.tool()
    def load_investigation(request:LoadRequest)->Envelope:
        """Load an allowlisted synthetic bundle or inspect an existing case/revision/catalog."""
        if request.bundle_id:
            return backend.request("POST",f"/api/v1/bundles/{request.bundle_id}/load")
        path=f"/api/v1/investigations/{request.investigation_id}"
        if request.catalog:path+="/"+request.catalog
        query={k:v for k,v in dict(revision=request.revision,cursor=request.cursor,limit=request.limit).items() if v is not None}
        if request.catalog and request.revision is None:
            return Envelope(request_id=uuid.uuid4().hex,error="INVALID_INPUT")
        return backend.request("GET",path+"?"+urlencode(query))
    @server.tool()
    def investigate_failure(request:InvestigateRequest)->Envelope:
        """Run the shared deterministic engine on an exact persisted case revision."""
        return backend.request("POST",f"/api/v1/investigations/{request.investigation_id}/analyses",request.model_dump(mode="json",exclude={"investigation_id"}))
    @server.tool()
    def get_evidence(request:EvidenceRequest)->Envelope:
        """Retrieve only sanitized evidence scoped to a case and immutable revision."""
        query=urlencode({"revision":request.revision,"evidence_ids":request.evidence_ids},doseq=True)
        return backend.request("GET",f"/api/v1/investigations/{request.investigation_id}/evidence?"+query)
    return server

def main():
    try:backend=Backend(os.environ.get("FLOWTRACE_BACKEND_URL",""),os.environ.get("FLOWTRACE_LOCAL_TOKEN",""))
    except ValueError:raise SystemExit("Set FLOWTRACE_BACKEND_URL=http://127.0.0.1:8000 and FLOWTRACE_LOCAL_TOKEN securely.") from None
    create_server(backend).run(transport="stdio")

if __name__=="__main__":main()
