# Part 1 · Chapter 3 · Sitara splits the dinner bill
total = 86.50
people = int(input("How many people? "))

share = total / people
print("Exact share:", share)
print(f"Each person pays £{round(share, 2)}")

budget = 30
print("Under budget?", share <= budget)
print("Big table?", people > 4)
