# Try 1 · Ask a new question

Change `QUESTION` in `agent.py` to:

> What can I get at Kai's Café for under £5 tonight?

Run it again. Watch the `[model asked for tool: ...]` line: does the agent ask for the whole menu or only vegetarian dishes? Check its answer against `python tools.py` or the rows in `cafe.db`. Sold-out dishes (`available_tonight = 0`) should not be offered.
