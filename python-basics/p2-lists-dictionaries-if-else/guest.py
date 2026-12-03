# Part 2 · Chapter 2 · a guest card: add keys, check keys
guest = {"name": "Sophie", "city": "London"}
guest["allergy"] = "nuts"
guest["guests"] = 2
print(guest)
print("allergy" in guest)
print(len(guest), "keys")
print(guest["name"], "from", guest["city"], "is allergic to", guest["allergy"])
