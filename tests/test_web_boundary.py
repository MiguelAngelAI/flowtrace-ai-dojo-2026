"""Browser visibility of sanitized access errors; authorization stays enforced."""
import json
import pytest
from flowtrace.api.app import Boundary

@pytest.mark.parametrize("origin,host,duplicate,readable", [
    ("http://127.0.0.1:3000","127.0.0.1:8000",False,True),
    ("http://localhost:3000","localhost:8000",False,True),
    ("https://evil.invalid","127.0.0.1:8000",False,False),
    ("http://127.0.0.1:3000","evil.invalid",False,False),
    ("http://127.0.0.1:3000","127.0.0.1:8000",True,False),
])
def test_rejection_cors_only_for_trusted_browser_origin(origin,host,duplicate,readable):
    async def forbidden_app(*args):
        pytest.fail("Unauthorized request reached the application")
    boundary=Boundary(forbidden_app,"synthetic-token-00000000000000000000000",{"localhost:8000","127.0.0.1:8000"},{"http://localhost:3000","http://127.0.0.1:3000"})
    headers=[(b"host",host.encode()),(b"origin",origin.encode()),(b"authorization",b"Bearer invalid")]
    if duplicate:headers.append((b"origin",b"https://evil.invalid"))
    scope=dict(type="http",method="POST",path="/api/v1/investigations",headers=headers)
    sent=[]
    async def receive():return {"type":"http.request","body":b""}
    async def send(message):sent.append(message)
    coro=boundary(scope,receive,send)
    with pytest.raises(StopIteration):coro.send(None)
    assert sent[0]["status"]==403
    output=dict(sent[0]["headers"])
    assert output.get(b"access-control-allow-origin")== (origin.encode() if readable else None)
    assert json.loads(sent[1]["body"])["error"]=="FORBIDDEN"
    assert json.loads(sent[1]["body"])["data"] is None
