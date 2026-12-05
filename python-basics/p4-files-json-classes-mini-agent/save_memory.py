import json

memory = {"name": "Ella", "drink": "tea", "city": "London"}

text = json.dumps(memory)
print("As JSON text:", text)

with open("memory.json", "w") as f:
    f.write(text)

print("Saved to memory.json")
