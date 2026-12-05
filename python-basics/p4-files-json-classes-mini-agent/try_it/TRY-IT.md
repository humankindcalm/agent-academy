# Try it yourself · Python Basics for AI Agents · Part 4

Starter code: the files in this folder's parent (`notes.py`, `save_memory.py`, `load_memory.py`, `agent.py`, `mini_agent.py`).
Solutions are in `try_it/solutions/`. Try first, then compare.

1. **Save the café orders (Chapter 1).** Make a list `orders = ["latte", "tea", "croissant"]`. Save it to `orders.json` with `json.dumps`, then read it back with `json.loads` and print how many orders there are.
   Expected output: `Saved 3 orders` then `Loaded: ['latte', 'tea', 'croissant']` then `Orders today: 3`

2. **Teach the Agent to forget (Chapter 2).** In `agent.py`, add a method `forget(self, key)` that removes a key from `self.memory` (use `self.memory.pop(key, None)` so a missing key never crashes). Then call `sitara.forget("drink")` and ask again.
   Expected output: `Sitara: Your drink is tea.` then `Sitara: I don't know your drink yet.`

3. **Give the mini agent a second tool (Chapter 3).** In `mini_agent.py`, add a function `hours_tool(day)` that returns the café's opening hours from a dictionary (for example `{"monday": "8am to 6pm", "sunday": "10am to 4pm"}`), and a new rule in `reply`: `hours sunday`. Unknown days get a calm "Sorry" reply, not a crash.
   Expected output for `hours sunday`: `Sitara: We're open 10am to 4pm on sunday.` and for `hours friday`: `Sitara: Sorry, I don't have the hours for friday.`
