"""Shows Maya's test files, the same way on Windows and Mac.  Run:  python show.py tasks | drafts | sent"""
import os
import sqlite3
import sys

what = sys.argv[1]
if what == "tasks":
    for row in sqlite3.connect("tasks.db").execute("SELECT * FROM tasks"):
        print(row)
else:
    path = what + ".json"
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            print(f.read())
    else:
        print(f"{path}: no such file")
