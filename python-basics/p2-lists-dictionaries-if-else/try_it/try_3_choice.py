# Try it yourself 3 · Python Basics for AI Agents · Part 2
# A train trip from London to Paris. Help Sitara choose.
# 1. Run it. Which line prints?
# 2. Change minutes to 20 and run again. Then 5.
# 3. Add an elif: if minutes < 10 and bags > 1, print "Run! Take the lift."
minutes = 45
bags = 2
if minutes >= 30:
    print("Plenty of time. Get a coffee.")
elif minutes >= 10:
    print("Walk to the platform now.")
else:
    print("Hurry to the train!")
