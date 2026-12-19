"""Episode 2: the agent's long-term memory. A plain JSON file, so you can open it and read it."""
import json
import os
import re

MEMORY_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "memory.json")

# Things an AI coworker must NEVER write down. Checked by our code, not by the model.
NEVER_STORE = re.compile(r"password|passcode|\bpin\b|salary|card number|\b\d{12,19}\b", re.IGNORECASE)


def _load():
    if not os.path.exists(MEMORY_PATH):
        return {}
    with open(MEMORY_PATH, encoding="utf-8") as f:
        return json.load(f)


def _save(data):
    with open(MEMORY_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def remember(person, fact):
    """Save one fact about a person. Refuse anything secret."""
    if NEVER_STORE.search(fact):
        return "Refused: that looks private (a password, PIN, salary or card number). Not saved."
    data = _load()
    data.setdefault(person, [])
    if fact not in data[person]:
        data[person].append(fact)
    _save(data)
    return f"Saved for {person}: {fact}"


def recall(person):
    """Return everything we remember about a person (empty list if nothing)."""
    return _load().get(person, [])


def forget(person):
    """Delete everything about a person. The user stays in control."""
    data = _load()
    removed = data.pop(person, [])
    _save(data)
    return f"Forgot {len(removed)} fact(s) about {person}."


REMEMBER_SCHEMA = {
    "name": "remember",
    "description": "Save one useful work fact about an employee for next time, e.g. their laptop model or a fix that worked. Never passwords or private details.",
    "input_schema": {
        "type": "object",
        "properties": {
            "person": {"type": "string", "description": "The employee's first name, e.g. Ella"},
            "fact": {"type": "string", "description": "One short fact to remember"},
        },
        "required": ["person", "fact"],
    },
}

RECALL_SCHEMA = {
    "name": "recall",
    "description": "Read what we already remember about an employee. Call this first, before asking them questions.",
    "input_schema": {
        "type": "object",
        "properties": {"person": {"type": "string", "description": "The employee's first name"}},
        "required": ["person"],
    },
}

if __name__ == "__main__":
    # Try memory by hand, no AI involved:  python memory.py
    print(remember("Ella", "Laptop: ThinkPad T14"))
    print(remember("Ella", "VPN error on Tuesday was fixed by restarting the VPN app"))
    print(remember("Ella", "Her password is Sunflower42"))
    print(recall("Ella"))
