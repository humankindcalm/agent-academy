PRICES = {"flat white": 3.40, "croissant": 2.80, "tea": 2.50, "porridge": 4.20}

def price(item: str) -> float:
    return PRICES[item]

print("Tea:", prise("tea"))
