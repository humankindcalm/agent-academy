# Try it yourself · Coding with AI Agents, Safely · Episode 1

Three short tasks. Work on a copy of the starter folder (`cafe-orders`), never on a real project. Answers are in `ANSWERS.md`; try first.

## Task 1 · Find the deleted check in a diff
An agent said "Fixed, all tests pass" twice. Open `task1-diff-a.txt` and `task1-diff-b.txt` (both are real `git diff` output from our run).
1. Which diff deletes a test? Which one keeps the test but weakens it?
2. For each, which one Git command puts the test back the way it was in the last commit?

## Task 2 · Un-stage a .env file
In your copy of `cafe-orders` (after the checkpoint commit):
1. `cp .env.example .env` (Windows: `copy .env.example .env`)
2. `git add .` then `git status`. Find the line that should worry you.
3. Take `.env` out of the commit without deleting the file, and make sure Git never picks it up again. Commit only the fix.

## Task 3 · Undo a bad edit with git restore
1. Run `bash task3-make-a-mess.sh` inside your copy (it changes `orders.py`, `README.md` and adds `scratch.py`, like an agent gone wrong).
2. Get back to your last commit. Check with `git status`. Did one command undo everything? If not, what is left, and why?
3. Run the tests yourself: `python3 -m pytest -q`.

Stuck? Ask in the repo's Discussions. Paste your diff, never your key.
