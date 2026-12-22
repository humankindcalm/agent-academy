"""try_client.py: plays the AI app's part. It plugs into the server, asks what tools it has, and calls them."""
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

server = StdioServerParameters(command="python", args=["pantry_server.py"])

async def main():
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            print("Tools:", [t.name for t in tools.tools])
            result = await session.call_tool("list_pantry", {})
            print("Pantry:", result.content[0].text)

asyncio.run(main())
