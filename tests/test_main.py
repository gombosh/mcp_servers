import pytest
from fastmcp import Client
from main import app

@pytest.fixture
async def mcp_client():
    """
    Pytest fixture to create an in-memory FastMCP client connected to the server.
    """
    async with Client(app) as client:
        yield client

async def test_hello(mcp_client: Client):
    """
    Tests the 'hello' tool of the FastMCP server.
    """
    result = await mcp_client.call_tool("hello", {})
    assert result.content[0].text == "world"
