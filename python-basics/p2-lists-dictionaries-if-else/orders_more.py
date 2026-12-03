# Part 2 · Chapter 1 · change, check and remove an order
orders = ["flat white", "croissant", "tea"]
orders[1] = "scone"
print(orders)
print("tea" in orders)
orders.remove("tea")
print(orders)
print("tea" in orders)
