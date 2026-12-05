PRICES = {"flat white": 3.40, "croissant": 2.80, "tea": 2.50, "porridge": 4.20}

def price(item: str) -> float:
    """Return the price of one menu item, in pounds."""
    return PRICES[item]

def bill(items: list[str]) -> float:
    """Add up the price of every item in the order."""
    total = 0.0
    for item in items:
        total = total + price(item)
    return round(total, 2)

print("Tea:", price("tea"))
print("Bill:", bill(["flat white", "croissant"]))

TOOLS = {"price": price, "bill": bill}
tool_name = "price"
print("Tool", tool_name, "says:", TOOLS[tool_name]("porridge"))
