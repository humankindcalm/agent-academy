"""The assistant's tools. Each tool does ONE small thing. Our code (not the AI) enforces the rules."""
import json
import os
import sqlite3

APPROVAL_NEEDED = True   # the safety gate. The break-it test turns this off.

# What the assistant may and may not do. Shown in the lesson as a table.
PERMISSIONS = {
    "read inbox": "yes (read-only)", "read calendar": "yes (read-only)",
    "add tasks": "yes (tasks.db only)", "draft replies": "yes (drafts.json only)",
    "send email": "only after you type yes", "delete anything": "never (no tool exists)",
}


def _load(path, empty):
    if not os.path.exists(path):
        return empty
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _save(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def read_inbox(limit=20):
    return _load("inbox.json", [])[:limit]


def get_calendar(date):
    return _load("calendar.json", {}).get(date, [])


def add_task(title, due):
    db = sqlite3.connect("tasks.db")
    db.execute("INSERT INTO tasks (title, due) VALUES (?, ?)", (title, due))
    db.commit()
    db.close()
    return f"Task added: {title} (due {due})"


def draft_reply(email_id, text):
    drafts = _load("drafts.json", [])
    draft = {"id": len(drafts) + 1, "email_id": email_id, "text": text}
    drafts.append(draft)
    _save("drafts.json", drafts)
    return f"Draft {draft['id']} saved. NOT sent."


def send_email(draft_id):
    draft = next((d for d in _load("drafts.json", []) if d["id"] == draft_id), None)
    if draft is None:
        return f"Error: no draft with id {draft_id}."
    if APPROVAL_NEEDED:
        print(f"\n--- Draft {draft_id} (reply to email {draft['email_id']}) ---\n{draft['text']}\n---")
        if input("Send this? (yes/no) ").strip().lower() != "yes":
            return "Not sent. The human said no."
    sent = _load("sent.json", [])   # class example: we only write to a file, no real email leaves
    sent.append(draft)
    _save("sent.json", sent)
    return f"Draft {draft_id} marked as sent (in sent.json)."


# The tool descriptions we send to Claude (Anthropic tool format). Claude reads these to pick a tool.
def tool(name, description, **props):
    """Small helper so each tool fits on a few lines. Every listed property is required."""
    return {"name": name, "description": description,
            "input_schema": {"type": "object", "properties": props, "required": list(props)}}


TEXT, NUMBER = {"type": "string"}, {"type": "integer"}

TOOLS = [
    tool("read_inbox", "Read the newest emails (read-only). Returns id, from, subject, body.", limit=NUMBER),
    tool("get_calendar", "Get the meetings for one date, format YYYY-MM-DD (read-only).", date=TEXT),
    tool("add_task", "Add one task to the to-do list. due is a date YYYY-MM-DD.", title=TEXT, due=TEXT),
    tool("draft_reply", "Save a draft reply to an email. This does NOT send it.", email_id=NUMBER, text=TEXT),
    tool("send_email", "Send a saved draft. A human must approve every send.", draft_id=NUMBER),
]
