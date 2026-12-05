PRICES = {"flat white": 3.40, "croissant": 2.80, "tea": 2.50, "porridge": 4.20}

def price(item: str) -> float:
    """Return the price of one menu item, in pounds."""
    return PRICES[item]

def reply(order: dict) -> str:
    """Price one order, or give a calm, friendly reply."""
    try:
        qty = int(order["qty"])
        total = price(order["item"]) * qty
        return f"{qty} x {order['item']}: £{total:.2f}"
    except ValueError:
        return "Sorry, please type the number in digits, like 2."
    except KeyError:
        return f"Sorry, we don't have {order['item']} tonight."

orders = [{"item": "tea", "qty": "2"},
          {"item": "croissant", "qty": "two"},
          {"item": "pizza", "qty": "1"},
          {"item": "porridge", "qty": "1"}]

for order in orders:
    print("Sitara:", reply(order))
print("Every guest got a reply.")
