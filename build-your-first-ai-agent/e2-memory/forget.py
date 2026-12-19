"""Let a person see and delete what the agent remembers.  Run:  python forget.py Ella"""
import sys
from memory import recall, forget

person = sys.argv[1] if len(sys.argv) > 1 else "Ella"
print("Remembered:", recall(person))
print(forget(person))
