# Try it yourself 1 · Loops
# 1. Add your own order (for example "hot chocolate") to the list and run again.
# 2. Change range(1, 4) so Sitara gets tables 1 to 6 ready.
# 3. Put "CLOSE" earlier in the last list. Which orders are never served?
orders = ["flat white", "croissant", "tea", "porridge"]

for order in orders:
    print("Serving:", order)

for table in range(1, 4):
    print("Table", table, "is ready")

for order in ["tea", "cake", "CLOSE", "soup"]:
    if order == "CLOSE":
        print("Kitchen closed. Goodnight!")
        break
    print("Serving:", order)
