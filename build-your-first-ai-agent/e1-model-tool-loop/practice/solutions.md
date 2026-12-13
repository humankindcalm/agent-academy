# Solutions

## Try 1 · New question
```python
QUESTION = "What can I get at Kai's Cafe for under £5 tonight?"
```
The model usually calls `get_menu({})` (all dishes), then filters by price and `available_tonight` itself. Your code still only reads; the model only asks.

## Try 2 · Cap the loop at 5 turns
Replace `while True:` with a counted loop and an `else` that runs only if the cap is reached:
```python
MAX_TURNS = 5

for turn in range(MAX_TURNS):
    response = client.messages.create(
        model=MODEL,
        max_tokens=16000,
        tools=[GET_MENU_SCHEMA],
        messages=messages,
    )
    if response.stop_reason != "tool_use":
        break  # final answer
    messages.append({"role": "assistant", "content": response.content})
    results = []
    for block in response.content:
        if block.type == "tool_use":
            print(f"[model asked for tool: {block.name}({block.input})]")
            results.append({
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": run_tool(block.name, block.input),
            })
    messages.append({"role": "user", "content": results})
else:
    print(f"Stopped after {MAX_TURNS} turns. Please try a simpler question.")
    raise SystemExit
```

## Try 3 · get_dish(name)
In `tools.py`:
```python
def get_dish(name):
    """Return one dish by name (not case sensitive), or None if it is not on the menu."""
    con = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    row = con.execute(
        "SELECT name, price, vegetarian, available_tonight FROM menu WHERE lower(name) = lower(?)",
        (name,),
    ).fetchone()
    con.close()
    return dict(row) if row else None


GET_DISH_SCHEMA = {
    "name": "get_dish",
    "description": "Get one dish from Kai's Cafe menu by its exact name. Returns null if it is not on the menu.",
    "input_schema": {
        "type": "object",
        "properties": {"name": {"type": "string", "description": "The dish name, e.g. Avocado toast"}},
        "required": ["name"],
    },
}
```
In `agent.py`:
```python
from tools import get_menu, get_dish, GET_MENU_SCHEMA, GET_DISH_SCHEMA

TOOLS = {"get_menu": get_menu, "get_dish": get_dish}

def run_tool(name, tool_input):
    if name not in TOOLS:
        return f"Error: there is no tool called '{name}'. The tools are: get_menu, get_dish."
    return json.dumps(TOOLS[name](**tool_input))

# and in the API call:
#     tools=[GET_MENU_SCHEMA, GET_DISH_SCHEMA],
```
Both tools only read. An agent that can only look is a safe first agent.
