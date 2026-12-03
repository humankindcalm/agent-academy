# Part 2 · Chapter 1 · two names, one list
today = ["flat white", "croissant"]
tomorrow = today
tomorrow.append("tea")
print("Today:", today)

fresh = today.copy()
fresh.append("scone")
print("Today:", today)
print("Fresh:", fresh)
