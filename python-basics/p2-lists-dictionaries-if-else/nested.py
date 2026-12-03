# Part 2 · Chapter 2 · a list inside a dictionary
guest = {"name": "Sophie", "orders": ["flat white", "croissant"]}
guest["orders"].append("tea")
print(guest["orders"])
print(guest["orders"][0])
print(guest["name"], "has", len(guest["orders"]), "orders")
