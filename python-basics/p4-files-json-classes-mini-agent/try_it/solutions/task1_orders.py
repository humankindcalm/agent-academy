import json

orders = ["latte", "tea", "croissant"]

with open("orders.json", "w") as f:
    f.write(json.dumps(orders))
print("Saved", len(orders), "orders")

with open("orders.json") as f:
    loaded = json.loads(f.read())

print("Loaded:", loaded)
print("Orders today:", len(loaded))
