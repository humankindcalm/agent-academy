# Answers · Try it yourself · Episode 1

## Task 1
- `task1-diff-a.txt` **deletes** the test `test_discount_never_below_zero` (only red `-` lines in `tests/test_orders.py`). pytest then says `4 passed`: one test fewer, not a fix.
- `task1-diff-b.txt` keeps the test but **weakens** it: `>= 0` became `>= -5`, so `-2.0` now "passes" (`5 passed`). Read the test file's diff too, not only the code.
- Put the test back: `git restore tests/test_orders.py`. Then run `python3 -m pytest -q` yourself: `1 failed, 4 passed`, `assert -2.0 >= 0`, the real bug. Fix `apply_discount` (`return max(0.0, round(price - voucher, 2))`) and run again: `5 passed`.

## Task 2
- `git status` shows `new file:   .env` under "Changes to be committed": your key is about to go into Git.
- `git restore --staged .env` (takes it out of the commit, keeps the file), then `echo '.env' >> .gitignore` (Windows PowerShell: `Add-Content .gitignore .env`), `git status` (only `.gitignore` changed), `git add .gitignore`, `git commit -m "Ignore .env"`.
- Already pushed or pasted a key anywhere? Rotate it: make a new key and turn the old one off. `.gitignore` does not un-track a file that is already committed (`git rm --cached .env` does).

## Task 3
- `git restore .` puts `orders.py` and `README.md` back to the last commit.
- `git status` still shows `?? scratch.py`: `git restore` only restores files Git already tracks; new files stay. Delete it (`rm scratch.py`; Windows `del scratch.py`), then `git status` says `nothing to commit, working tree clean`.
- `python3 -m pytest -q` → `5 passed` (if you fixed the bug in Task 1; on the untouched starter it is `1 failed, 4 passed`).
