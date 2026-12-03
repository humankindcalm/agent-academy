# Part 2 · Chapter 2 · a chat is a list of messages
chat = [
    {"role": "user", "content": "Table for two at 8 pm?"},
    {"role": "assistant", "content": "Yes, we have a table at 8 pm."},
]
chat.append({"role": "user", "content": "Any vegan dishes?"})

print(len(chat), "messages")
print(chat[0]["content"])
print(chat[-1]["role"], "said:", chat[-1]["content"])
