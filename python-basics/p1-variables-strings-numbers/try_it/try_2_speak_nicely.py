# Try it yourself 2 · Python Basics for AI Agents · Part 1
# A guest typed their name in a hurry. Make Sitara greet them nicely.
# 1. Run it as it is and look at the messy name.
# 2. Use .strip() and .title() so it prints: Good evening, Liam! Your table is 7.
# 3. Bonus: why does "Your table is " + 7 crash, and what are two ways to fix it?
guest = "   lIAM  "
table = 7
print(f"Good evening, {guest}! Your table is {table}.")
