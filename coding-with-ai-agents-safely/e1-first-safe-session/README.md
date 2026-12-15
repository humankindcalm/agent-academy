# Coding with AI Agents for Beginners: Read the Diff

Free code for the video **"Coding with AI Agents for Beginners: Read the Diff"** (course: Coding with AI Agents, Safely, for beginners) by Humankind Labs.

Let an AI coding agent change real code, then check every change yourself: keep keys out, read the diff, run the tests, undo in one command.

## What's here
- `cafe-orders/` – the starter project (Kai's Café order maths). Python 3 + pytest only.
  - Run the tests: `python3 -m pytest -q` (one test fails on purpose: that's the bug the video fixes).
  - There is no `.env` file. Copy `.env.example` to `.env` and use a test key, never a real one.
- `practice/` – three "Try it yourself" tasks (`README.md`) with answers (`ANSWERS.md`). Try first. `check.sh` checks the answers in a throwaway copy.
- `expected-output/` – the real terminal output from our tested run of each step shown in the video.

## Setup
```
pip install pytest
cd cafe-orders
python3 -m pytest -q
```

## Honesty note
The café, its prices and the key are invented; the key in the expected output is a fake test key. The agent's two file edits in the video were made by our own script so the run can be repeated. Humankind is not affiliated with, sponsored by or endorsed by Anthropic, GitHub, Microsoft, Cursor or OpenAI.

Stuck? Ask in Discussions. Paste your diff, never your key.
