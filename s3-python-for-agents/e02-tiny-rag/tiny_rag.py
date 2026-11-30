import re
from pathlib import Path

SMALL = {"is", "there", "any", "anything", "do", "you", "have", "the", "a", "what"}

def words(text):
    return set(re.findall(r"[a-z]+", text.lower())) - SMALL

lines = Path("menu.txt").read_text(encoding="utf-8").splitlines()
question = input("Ask the menu: ")

best, best_no = 0, 0
for no, line in enumerate(lines, start=1):
    score = len(words(question) & words(line))
    if score > best:
        best, best_no = score, no

if best == 0:
    print("I can't find that in the menu.")
else:
    found = lines[best_no - 1]
    print(found, f"[menu.txt, line {best_no}]")
    prompt = f"Answer only from: {found}\nQuestion: {question}"
    print(prompt)
