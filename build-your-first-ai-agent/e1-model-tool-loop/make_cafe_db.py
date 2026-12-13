"""Make cafe.db: the tiny menu database for Kai's Cafe (Episode 1).

Run:  python make_cafe_db.py
Standard library only. All dishes are invented. Prices are in pounds (GBP).
The first six items match Kai's Cafe from the SQL and APIs lessons (same names, same prices).
"""
import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cafe.db")

# (name, price in GBP, vegetarian 1/0, available_tonight 1/0)
MENU = [
    ("Flat white",             3.20, 1, 1),
    ("Oat latte",              3.60, 1, 1),
    ("Earl Grey tea",          2.40, 1, 1),
    ("Iced matcha",            3.90, 1, 0),   # sold out tonight
    ("Blueberry muffin",       2.80, 1, 1),
    ("Avocado toast",          6.50, 1, 1),
    ("Mushroom risotto",      11.50, 1, 1),
    ("Chicken and leek pie",  12.00, 0, 1),
    ("Fish finger sandwich",   8.50, 0, 0),   # sold out tonight
    ("Tomato soup and bread",  6.00, 1, 1),
]

if os.path.exists(DB_PATH):
    os.remove(DB_PATH)  # start fresh every time

con = sqlite3.connect(DB_PATH)
con.execute("""
    CREATE TABLE menu (
        id                INTEGER PRIMARY KEY,
        name              TEXT    NOT NULL,
        price             REAL    NOT NULL,   -- pounds
        vegetarian        INTEGER NOT NULL,   -- 1 = yes, 0 = no
        available_tonight INTEGER NOT NULL    -- 1 = yes, 0 = no
    )
""")
con.executemany(
    "INSERT INTO menu (name, price, vegetarian, available_tonight) VALUES (?, ?, ?, ?)",
    MENU,
)
con.commit()
con.close()
print(f"Made cafe.db with {len(MENU)} dishes for Kai's Cafe.")
