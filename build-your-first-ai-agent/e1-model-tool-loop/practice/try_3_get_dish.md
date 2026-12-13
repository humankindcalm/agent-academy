# Try 3 · Add a second read-only tool: get_dish(name)

Add a tool that returns **one** dish by name, for example `get_dish("Avocado toast")`.

1. In `tools.py`, write `get_dish(name)` (read-only, use a `?` placeholder) and its schema `GET_DISH_SCHEMA`.
2. In `agent.py`, import both, add `"get_dish": get_dish` to `TOOLS`, send `tools=[GET_MENU_SCHEMA, GET_DISH_SCHEMA]`, and update the error message so it names both tools.
3. Ask: "How much is the avocado toast, and is it on tonight?"
