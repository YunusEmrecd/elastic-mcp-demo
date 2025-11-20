import asyncio
from typing import Any, Dict, List

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent, CallToolResult

from .elastic_client import ElasticClient
server = Server("elastic_mcp-server")
elastic = ElasticClient()

@server.list_tools()
async def list_tools() -> List[Tool]:
    return [
        Tool(
            name="search_documents",
            description="Search an Elasticsearch index",
            inputSchema={
                "type": "object",
                "properties": {
                    "index": {"type": "string"},
                    "query": {"type": "string"},
                },
                "required": ["index", "query"]
            }
        )
    ]

@server.call_tool()
async def call_tool(name: str, arguments: Dict[str, Any]):
    if name != "search_documents":
        return CallToolResult(content=[
            TextContent(type="text", text=f"Tool not found: {name}")
        ])

    index = arguments["index"]
    query = arguments["query"]
    size = arguments.get("size", 10)

    results = elastic.search_documents(index, query, size)

    text = ""
    for hit in results:
        text += f"ID: {hit['_id']}\nScore: {hit['_score']}\n{hit['_source']}\n\n"

    if not text:
        text = "No results found."

    return CallToolResult(content=[TextContent(type="text", text=text)])

async def main():
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())

if __name__ == "__main__":
    asyncio.run(main())