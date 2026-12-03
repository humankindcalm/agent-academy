# Try it yourself 2 · Python Basics for AI Agents · Part 2
# A study chat in Dublin. Give Sitara one more message to read.
# 1. Append a new message: {"role": "user", "content": "Can you quiz me on lists?"}
# 2. Print how many messages there are, and who said the last one.
# 3. Print chat[0].get("time", "no time given"). Why is there no crash?
chat = [
    {"role": "user", "content": "I have an exam on Friday."},
    {"role": "assistant", "content": "Good luck! What topic?"},
]
print(chat[-1]["content"])
