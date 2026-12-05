with open("notes.txt", "w") as f:
    f.write("Ella likes tea\n")

with open("notes.txt", "w") as f:
    f.write("Kai likes coffee\n")

with open("notes.txt") as f:
    print(f.read())
