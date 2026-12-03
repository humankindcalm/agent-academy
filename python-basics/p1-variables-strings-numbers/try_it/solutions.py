# Try it yourself · one possible answer for each task (try first, then peek!)

# 1 · a new box, then new contents in the same box
city = "Edinburgh"
print("Sitara remembers your city:", city)
city = "Lisbon"
print("Sitara remembers your city:", city)

# 2 · speak nicely
guest = "   lIAM  "
table = 7
print(f"Good evening, {guest.strip().title()}! Your table is {table}.")
print("Your table is " + str(table))

# 3 · café tip
bill = 23.40
friends = 4
with_tip = bill * 1.10
share = round(with_tip / friends, 2)
print("Each friend pays:", share)
print("Under 7 each?", share < 7)
