# Try it yourself 3 · Stay calm
# 1. Add an order with qty "-1". Does it crash? Should it? Add a check that replies
#    "Sorry, the number must be 1 or more." (hint: if qty < 1 inside reply).
# 2. Add an order {"item": "tea"} with no "qty" key. Which error do you get? Read the last line first.
# 3. Make the KeyError reply name two things that ARE on the menu.
PRICES = {"flat white": 3.40, "croissant": 2.80, "tea": 2.50, "porridge": 4.20}

def price(item: str) -> float:
    return PRICES[item]

def reply(order: dict) -> str:
    try:
        qty = int(order["qty"])
        total = price(order["item"]) * qty
        return f"{qty} x {order['item']}: £{total:.2f}"
    except ValueError:
        return "Sorry, please type the number in digits, like 2."
    except KeyError:
        return f"Sorry, we don't have {order['item']} tonight."

orders = [{"item": "tea", "qty": "2"}, {"item": "porridge", "qty": "-1"}]
for order in orders:
    print("Sitara:", reply(order))
