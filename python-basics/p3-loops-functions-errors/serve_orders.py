orders = ["flat white", "croissant", "tea", "porridge"]

for order in orders:
    print("Serving:", order)

print("All", len(orders), "orders served.")

for table in range(1, 4):
    print("Table", table, "is ready")

queue = ["soup", "salad", "cake"]
while len(queue) > 0:
    dish = queue.pop(0)
    print("Cooking:", dish, "| left:", len(queue))
print("Kitchen done.")

for order in ["tea", "cake", "CLOSE", "soup"]:
    if order == "CLOSE":
        print("Kitchen closed. Goodnight!")
        break
    print("Serving:", order)
