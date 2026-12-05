# Try it yourself 2 · Your own tool
# 1. Add "hot chocolate": 3.20 to PRICES.
# 2. Write a function tip(total: float) -> float that returns 10% of the total, rounded to 2 places.
# 3. Add it to TOOLS as "tip" and call it by its name: TOOLS["tip"](6.2)
PRICES = {"flat white": 3.40, "croissant": 2.80, "tea": 2.50, "porridge": 4.20}

def price(item: str) -> float:
    """Return the price of one menu item, in pounds."""
    return PRICES[item]

TOOLS = {"price": price}
print(TOOLS["price"]("tea"))
