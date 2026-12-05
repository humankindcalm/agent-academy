# Python Basics for AI Agents · Part 4: Files, JSON, Classes and Your First Mini Agent

GitHub folder: `python-basics/p4-files-json-classes-mini-agent` · standard library only, no installs (Python setup: Season 3 Episode 1, Python Setup).

| File | What it shows | Run |
|---|---|---|
| `notes.py` | open, with, write, read; `"w"` wipes the file (change line 4 to `"a"` to add) | `python notes.py` (Mac: `python3`) |
| `save_memory.py` | `import json`, `json.dumps`, save Sitara's memory to `memory.json` | `python save_memory.py` |
| `load_memory.py` | `json.loads`, `try` / `except FileNotFoundError` for the first run | `python load_memory.py` |
| `agent.py` | `class Agent`, `__init__`, attributes, methods, `self`; two names, one object | `python agent.py` |
| `mini_agent.py` | the mini agent: loads memory, loops over messages, uses a tool function, handles errors, saves | `python mini_agent.py` (run it twice) |
| `broken_load.py`, `broken_self.py`, `broken_indent.py` | the three real beginner errors from the lesson; read the last line first | run them to see the error |
| `try_it/` | 3 "Try it yourself" tasks (`TRY-IT.md`) and tested solutions | |
| `run_all.sh`, `OUTPUTS.md` | runs everything in a fresh folder and records the real outputs | `sh run_all.sh` |

No AI model yet: the mini agent's brain is plain `if` rules. Season 3, Python for Agents, gives it a real AI brain. More Python Basics parts are on the way.
