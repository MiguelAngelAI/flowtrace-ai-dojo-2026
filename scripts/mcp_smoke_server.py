"""Compatibility fixture only, not the T04 FlowTrace product MCP server."""
from mcp.server import MCPServer
from pydantic import BaseModel

server = MCPServer("FlowTrace T01 SDK compatibility")


class ProbeResult(BaseModel):
    received: int
    incremented: int


@server.tool()
def foundation_probe(value: int) -> ProbeResult:
    """Exercise typed tool input/output through the official SDK."""
    return ProbeResult(received=value, incremented=value + 1)


if __name__ == "__main__":
    server.run(transport="stdio")
