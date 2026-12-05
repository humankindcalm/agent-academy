PRICES = {"flat white": 3.40, "croissant": 2.80, "tea": 2.50, "porridge": 4.20}

def price(item: str) -> float:
    """Return the price of one menu item, in pounds."""
    return PRICES[item]

print("Tea:", price())
