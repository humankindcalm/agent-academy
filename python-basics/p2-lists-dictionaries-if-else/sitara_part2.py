# Part 2 · all three skills: she remembers, she reads, she chooses
orders = ["flat white"]
contains = ["walnuts", "chocolate", "butter"]
chat = [
    {"role": "user", "content": "A flat white, please."},
    {"role": "assistant", "content": "One flat white. Anything else?"},
    {"role": "user", "content": "A walnut brownie. I'm allergic to nuts."},
]

last = chat[-1]["content"].lower()
if "nuts" in last and "walnuts" in contains:
    reply = "Sorry, the brownie has walnuts. Try the lemon cake?"
elif "brownie" in last:
    orders.append("walnut brownie")
    reply = "One walnut brownie, coming up."
else:
    reply = "Sorry, could you say that again?"

chat.append({"role": "assistant", "content": reply})
print("Sitara:", reply)
print("Orders:", orders)
print(len(chat), "messages in the chat")
