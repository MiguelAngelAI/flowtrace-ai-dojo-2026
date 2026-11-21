"""Launch a real stdio subprocess, discover schemas and call a tool."""
import json
import sys
from pathlib import Path
from importlib.metadata import version
import anyio
from jsonschema import Draft202012Validator
from mcp import Client
from mcp.client.stdio import StdioServerParameters


async def smoke():
    server = Path(__file__).with_name("mcp_smoke_server.py").resolve()
    with anyio.fail_after(30):
        async with Client(StdioServerParameters(command=sys.executable, args=[str(server)], cwd=server.parent.parent), read_timeout_seconds=10) as client:
            tools = (await client.list_tools()).tools
            assert [tool.name for tool in tools] == ["foundation_probe"]
            tool = tools[0]
            Draft202012Validator.check_schema(tool.input_schema)
            Draft202012Validator.check_schema(tool.output_schema)
            arguments = {"value": 41}
            Draft202012Validator(tool.input_schema).validate(arguments)
            response = await client.call_tool(tool.name, arguments)
            assert not response.is_error
            assert response.structured_content == {"received": 41, "incremented": 42}
            Draft202012Validator(tool.output_schema).validate(response.structured_content)
            invalid = await client.call_tool(tool.name, {"value": {"invalid": "integer required"}})
            assert invalid.is_error
            return {"status": "PASS", "transport": "stdio subprocess", "mcp_version": version("mcp"),
                    "protocol_version": client.protocol_version, "server": client.server_info.name,
                    "tool": tool.name, "input_schema_valid": True, "output_schema_valid": True,
                    "round_trip": response.structured_content, "invalid_input_rejected": True,
                    "scope": "SDK compatibility only; no product tools or desktop host tested"}


if __name__ == "__main__":
    print(json.dumps(anyio.run(smoke), indent=2))
