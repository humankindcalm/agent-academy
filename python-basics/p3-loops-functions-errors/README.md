# Python Basics for AI Agents · Part 3: Loops, Functions and Errors

Free code for the lesson (folder `python-basics/p3-loops-functions-errors`). Standard library only: no installs, no API key.
Need Python and VS Code first? Agent Academy Season 3, Episode 1 "Python Setup" shows every step.

Run any file: `python serve_orders.py` (Windows) or `python3 serve_orders.py` (Mac).
Check everything at once: `python3 test_part3.py`

| File | Chapter | What it shows |
|---|---|---|
| one_order.py | 1 · Loops | the puzzle: Sitara serves one order, then stops |
| serve_orders.py | 1 · Loops | for over a list, range (stops before the last number), while until done, break |
| two_prices.py | 2 · Functions | the same tea with two prices (why functions) |
| show_price.py | 2 · Functions | print is not return: `Total: None` |
| sitara_tool.py | 2 · Functions | `price(item: str) -> float`, `bill()`, and a TOOLS dictionary: call a tool by its name |
| teas.py | 3 · Errors | input() is always text: `int(input(...))` |
| safe_digits.py, safe_orders.py | 3 · Errors | try / except ValueError and KeyError, a friendly fallback reply |
| broken/ | all | each file makes one real beginner error on purpose. Read the last line first. |
| try_it/ | all | three "Try it yourself" tasks |

`broken/forever.py` never stops on purpose. Stop it with Ctrl + C (Windows and Mac).
