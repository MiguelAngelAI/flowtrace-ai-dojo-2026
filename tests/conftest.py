import socket
import pytest


@pytest.fixture(autouse=True)
def engine_tests_have_no_network(monkeypatch, request):
    # Windows asyncio may use a local socket for wakeup. The separate MCP smoke
    # uses subprocess pipes and creates no HTTP listener.
    if request.node.get_closest_marker("mcp"):
        yield
        return
    attempts = []
    def deny(*args, **kwargs):
        attempts.append(True)
        raise AssertionError("Network access during deterministic test")
    monkeypatch.setattr(socket.socket, "connect", deny)
    monkeypatch.setattr(socket, "create_connection", deny)
    yield
    assert not attempts, "Even a caught attempted network call fails the test"
