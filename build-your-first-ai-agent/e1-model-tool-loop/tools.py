"""The agent's one tool: read Kai's Cafe menu. Read-only, so the model can look but never change anything."""
import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cafe.db")


def get_menu(vegetarian=None):
    """Return menu rows as a list of dicts. vegetarian=True/False filters; None returns everything."""
    # mode=ro opens the file READ-ONLY. Any INSERT/UPDATE/DELETE would fail.
    con = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row  # lets us turn each row into a dict
    sql = "SELECT name, price, vegetarian, available_tonight FROM menu"
    params = []
    if vegetarian is not None:
        sql += " WHERE vegetarian = ?"          # ? = a safe placeholder, never glue text into SQL
        params.append(1 if vegetarian else 0)
    rows = con.execute(sql, params).fetchall()
    con.close()
    return [dict(row) for row in rows]


# The tool's "label" that we send to the model: its name, what it does, what inputs it takes.
GET_MENU_SCHEMA = {
    "name": "get_menu",
    "description": (
        "Get Kai's Cafe menu from the database. Each dish has name, price (GBP), "
        "vegetarian (1 or 0) and available_tonight (1 or 0)."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "vegetarian": {
                "type": "boolean",
                "description": "true = only vegetarian dishes, false = only non-vegetarian. Leave out for all dishes.",
            }
        },
    },
}

if __name__ == "__main__":
    # Try the tool by hand, no AI involved:  python tools.py
    for dish in get_menu(vegetarian=True):
        print(dish)
