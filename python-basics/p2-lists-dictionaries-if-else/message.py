# Part 2 · Chapter 2 · Sitara reads a chat message
message = {"role": "user", "content": "Table for two at 8 pm?"}
print(message["role"])
print(message["content"])

print(message.get("time"))
print(message.get("time", "no time given"))

message["content"] = "Table for three at 8 pm?"
print(message)
