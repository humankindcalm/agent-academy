# Episode 1 · Your First AI Agent: Model + Tool + Loop

A plain chatbot guesses. An agent checks. This tiny agent answers "What's vegetarian at Kai's Café tonight?" by calling one **read-only** tool, `get_menu()`, that reads a small SQLite menu, then answers from the real rows.

**Watch:** [Build Your First AI Agent](https://www.youtube.com/@HumankindCalm/playlists) · Episode 1

| File | What it does |
|---|---|
| `make_cafe_db.py` | Creates `cafe.db`, a small menu (10 invented dishes, prices in £). Standard library only |
| `tools.py` | The one tool: `get_menu(vegetarian=None)`, opened read-only, plus the label (schema) the model sees |
| `agent.py` | The agent: model + tool + loop. Unknown tool name? It tells the model instead of crashing |
| `chatbot.py` | The same question with no tool, so you can see the model guess |
| `.env.example` | Copy to `.env` and paste your own API key. Never commit `.env` |
| `practice/` | 3 Try it yourself tasks, with answers in `solutions.md` |

## You need
- Python 3.10 or newer
- An Anthropic API key (from the Claude Console). Calls to the API may cost a little.

## Run it

**Windows (PowerShell)**
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python make_cafe_db.py
python agent.py
```

**Mac (Terminal)**
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python3 make_cafe_db.py
python3 agent.py
```
Open `.env` and paste your key after `ANTHROPIC_API_KEY=` before running `agent.py`.

## If something goes wrong
- `401 ... authentication_error`: the key in `.env` is wrong or still says `your-key-here`. Read the last line first.
- `No module named 'anthropic'`: the virtual environment is not active, or you skipped `pip install -r requirements.txt`.
- `no such table: menu`: run `python make_cafe_db.py` first.

## Try it yourself
1. Ask a new question: "What can I get for under £5 tonight?"
2. Cap the loop at 5 turns, so it can never run forever.
3. Add a second read-only tool: `get_dish(name)`.

Answers: [`practice/solutions.md`](practice/solutions.md). Built your own version? Share it in [Discussions → Show your build](https://github.com/humankindcalm/agent-academy/discussions).

## Official docs
- Tool use with the Claude API: https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview
- Anthropic Python SDK: https://github.com/anthropics/anthropic-sdk-python
- sqlite3: https://docs.python.org/3/library/sqlite3.html

Humankind Labs is not affiliated with Anthropic or any company named here. Kai's Café and every person in the examples are invented.
