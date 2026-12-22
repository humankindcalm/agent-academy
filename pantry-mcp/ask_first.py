"""ask_first.py: before any tool that changes something, the person says yes or no."""
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

server = StdioServerParameters(command="python", args=["pantry_server.py"])
CHANGES_THINGS = {"add_to_shopping_list"}

async def main():
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            name, args = "add_to_shopping_list", {"item": "parmesan"}
            if name in CHANGES_THINGS:
                answer = input(f"The app wants to {name}: {args['item']}. Allow? (y/n) ")
                if answer != "y":
                    print("Skipped. Nothing changed.")
                    return
            result = await session.call_tool(name, args)
            print(result.content[0].text)

asyncio.run(main())
