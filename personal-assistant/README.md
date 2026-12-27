# Build Your Own Personal AI Assistant with Claude or OpenAI

Code for the lesson "Build Your Own Personal AI Assistant with Claude or OpenAI" (course: Build Your First AI Agent, Humankind Labs).

The assistant works on a pretend test day for Maya, operations lead at an invented online shop. It reads 12 test emails and 6 meetings, sorts the inbox into Urgent, Today and Later, adds tasks, and drafts replies. It never sends anything unless you type exactly `yes`.

Nothing here touches your real email. The "inbox" and "calendar" are files on your computer, and "sending" only writes to a file called `sent.json`.

## What is in the folder

| File | What it does |
|---|---|
| `make_test_data.py` | Makes the test day: `inbox.json`, `calendar.json`, `tasks.db`. Run it again any time to start fresh. |
| `tools.py` | The four tools (read inbox, read calendar, add task, draft reply), plus `send_email` with the approval gate. |
| `assistant.py` | The agent loop: Claude picks a tool, your code runs it, up to 10 steps. |
| `show.py` | Prints your tasks, drafts or sent mail the same way on Windows and Mac. |
| `assistant_no_gate.py` | The break-it test from the lesson: the gate switched off (still only writes to `sent.json`). |
| `assistant_openai.py` | The same assistant with OpenAI's API instead (optional). |
| `expected/stub_run.py` | Runs the whole assistant with a test model, so you need no API key. |
| `expected/*.txt` | What each command printed when we ran it, so you can compare. |

## 1. What you need

- Python 3.10 or newer (python.org).
- VS Code, or any editor and terminal.
- A Claude API key only if you want the real model. The Claude API is paid (no free tier, minimum purchase $5, per Anthropic's pricing page). No key? Skip to step 5, the test model.

## 2. Set up (once)

Open this folder in VS Code (File, Open Folder), then Terminal, New Terminal. Type one line at a time.

Make a private box for this project's packages (a virtual environment):

| Windows | Mac |
|---|---|
| `python -m venv .venv` | `python3 -m venv .venv` |
| `.venv\Scripts\activate` | `source .venv/bin/activate` |

You should now see `(.venv)` at the start of the line. Inside it, plain `python` works on both. Then:

```
pip install -r requirements.txt
```

New terminal later? Activate again first. If you see `ModuleNotFoundError: No module named 'anthropic'`, you forgot this step.

## 3. Add your key (only for the real model)

| Windows | Mac |
|---|---|
| `copy .env.example .env` | `cp .env.example .env` |

Open `.env` and paste your key after `ANTHROPIC_API_KEY=`. Get a key at platform.claude.com (API keys page, Create key). The key stays in `.env`, which `.gitignore` keeps out of Git. Never share it or paste it into code.

## 4. Run order (same on Windows and Mac, inside `(.venv)`)

```
python make_test_data.py
python -c "import tools; print(tools.read_inbox(3))"
python assistant.py
python show.py tasks
python show.py drafts
python show.py sent
```

`python assistant.py` prints each step, like `[step 1] read_inbox({'limit': 20})`, then the sorted inbox and plan. It ends with "Nothing has been sent."

Try the gate by hand (draft 1 must exist first, so run the assistant or the test model before this):

```
echo no | python -c "import tools; print(tools.send_email(1))"
echo yes | python -c "import tools; print(tools.send_email(1))"
echo 'yes please' | python -c "import tools; print(tools.send_email(1))"
```

Only the exact word `yes` sends. "yes please" is not yes. Run `python make_test_data.py` again to reset the test day.

## 5. No key? Use the test model

`expected/stub_run.py` plays Claude with scripted choices. The loop, the tools and the files are all real.

```
python make_test_data.py
python expected/stub_run.py full
python show.py tasks
```

Other modes: `python expected/stub_run.py gated` (the gate inside the loop; type `no`), `nogate` (the break-it test), `maxsteps` (the 10-step safety limit). The test model needs no key and no packages, but running it inside `(.venv)` keeps things tidy.

## 6. Optional: OpenAI's API instead

```
pip install -r requirements-openai.txt
```

Add `OPENAI_API_KEY=your-key` to `.env`, check the model name at the top of `assistant_openai.py` against OpenAI's models page, then `python assistant_openai.py`. OpenAI's API has its own prices: check their pricing page. Same tools, same gate.

## Safety note

- The approval gate lives in code (`tools.py`), not in the prompt. Keep it.
- There is no delete tool, so the assistant cannot delete anything.
- `MAX_STEPS = 10` stops the loop from running forever.
- Before you connect a real Gmail account, start with read-only access (the `gmail.readonly` scope), keep the yes-only gate for anything that sends, and test on a test account first.
- `assistant_no_gate.py` exists only to show what goes wrong. Do not use it with real email.

Tools named for teaching only. Humankind Labs is not affiliated with Anthropic, Google, n8n or OpenAI.
