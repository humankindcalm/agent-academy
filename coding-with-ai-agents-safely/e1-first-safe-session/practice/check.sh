#!/bin/bash
# Real check of ANSWERS.md in a throwaway copy (run from code/practice): bash check.sh
set -u
T=$(mktemp -d); cp -r ../cafe-orders "$T/cafe-orders"; cd "$T/cafe-orders"
export GIT_AUTHOR_NAME=Kai GIT_AUTHOR_EMAIL=kai@example.com GIT_COMMITTER_NAME=Kai GIT_COMMITTER_EMAIL=kai@example.com
git init -q -b main && git add . && git commit -qm "Checkpoint: before the agent"
echo "== task 2"; cp .env.example .env; git add .; git status --short; git restore --staged .env; echo '.env' >> .gitignore; git status --short; git add .gitignore; git commit -qm "Ignore .env"; git status --short; echo "(clean above = ok)"
echo "== task 1 fix"; sed -i 's/    return round(price - voucher, 2)/    return max(0.0, round(price - voucher, 2))/' orders.py; python3 -m pytest -q | tail -1; git commit -qam "Fix"
echo "== task 3"; bash "$OLDPWD/task3-make-a-mess.sh"; git status --short; git restore .; git status --short; rm scratch.py; git status | tail -1; python3 -m pytest -q | tail -1
rm -rf "$T"
