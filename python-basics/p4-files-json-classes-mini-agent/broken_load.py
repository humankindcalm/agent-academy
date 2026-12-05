import json

with open("memory.json") as f:
    memory = json.loads(f.read())

print("Sitara remembers:", memory["drink"])
