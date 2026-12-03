# Try it yourself · one possible answer for each task (try first, then peek!)

# 1 · my orders
orders = ["latte", "orange juice", "green tea"]
print(orders[1])
orders.append("hot chocolate")
print(len(orders), orders[-1])
copy = orders.copy()
copy.append("water")
print(orders)
print(copy)

# 2 · chat
chat = [
    {"role": "user", "content": "I have an exam on Friday."},
    {"role": "assistant", "content": "Good luck! What topic?"},
]
chat.append({"role": "user", "content": "Can you quiz me on lists?"})
print(len(chat), "messages, last from", chat[-1]["role"])
print(chat[0].get("time", "no time given"))

# 3 · choice
minutes = 5
bags = 2
if minutes >= 30:
    print("Plenty of time. Get a coffee.")
elif minutes >= 10:
    print("Walk to the platform now.")
elif minutes < 10 and bags > 1:
    print("Run! Take the lift.")
else:
    print("Hurry to the train!")
