import json

try:
    with open("memory.json") as f:
        memory = json.loads(f.read())
except FileNotFoundError:
    memory = {}

print("Sitara remembers:", memory.get("drink", "nothing yet"))
