"""pantry_server.py: a tiny MCP server. It lets an AI app read Ella's pantry and add to her shopping list."""
import json
from pathlib import Path
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("pantry")
PANTRY = Path(__file__).parent / "pantry.json"

@mcp.tool()
def list_pantry() -> str:
    """Read what food is in the pantry right now."""
    items = json.loads(PANTRY.read_text())["pantry"]
    return ", ".join(items)

@mcp.tool()
def add_to_shopping_list(item: str) -> str:
    """Add one item to the shopping list. This changes a file, so the app should ask first."""
    data = json.loads(PANTRY.read_text())
    data["shopping"].append(item)
    PANTRY.write_text(json.dumps(data, indent=2))
    return f"Added {item}. Shopping list: {', '.join(data['shopping'])}"

if __name__ == "__main__":
    mcp.run()
