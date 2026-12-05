PRICES = {"flat white": 3.40, "croissant": 2.80, "tea": 2.50, "porridge": 4.20}

def show_price(item):
    print(PRICES[item])

total = show_price("tea")
print("Total:", total)
