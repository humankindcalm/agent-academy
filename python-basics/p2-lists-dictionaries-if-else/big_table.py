# Part 2 · Chapter 3 · comparisons with and / or
guests = int(input("How many guests? "))
hour = 20

if guests > 6 and hour >= 19:
    print("Big dinner table. Please call ahead.")
elif guests == 1 or guests == 2:
    print("A cosy table for", guests)
else:
    print("Table for", guests, "is ready.")
