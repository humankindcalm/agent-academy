# Part 2 · Chapter 3 · Sitara makes her first choice
allergy = "nuts"
dish = "walnut brownie"
contains = ["walnuts", "nuts", "chocolate"]

if allergy in contains:
    print(f"Sorry, the {dish} contains {allergy}.")
elif "milk" in contains:
    print("It has milk. We have oat milk too.")
else:
    print(f"Enjoy your {dish}!")
