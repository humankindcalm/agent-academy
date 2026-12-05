PRICES = {"flat white": 3.40, "croissant": 2.80, "tea": 2.50, "porridge": 4.20}

def price(item: str) -> float:
    return PRICES[item]

orders = [{"item": "tea", "qty": "2"},
          {"item": "croissant", "qty": "two"},
          {"item": "porridge", "qty": "1"}]

for order in orders:
    qty = int(order["qty"])
    print(qty, "x", order["item"], "=", price(order["item"]) * qty)
