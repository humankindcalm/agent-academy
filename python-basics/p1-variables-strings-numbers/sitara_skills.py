# Part 1 · all three skills together: remember, speak nicely, do maths and compare
name = input("What's your name? ").strip().title()
people = int(input("How many people at dinner? "))
total = 86.50

share = round(total / people, 2)
print(f"Nice to meet you, {name}.")
print(f"{name}, each person pays £{share}.")
print("Under £30 each?", share <= 30)
