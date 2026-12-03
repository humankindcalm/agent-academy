# Runs every demo file and checks the exact output shown in the script (python3 test_part2.py)
import subprocess, sys, pathlib
HERE = pathlib.Path(__file__).parent

def run(name, stdin="", src=None):
    cmd = [sys.executable, "-c", src] if src else [sys.executable, str(HERE / name)]
    r = subprocess.run(cmd, input=stdin, capture_output=True, text=True)
    return r.stdout, r.stderr.strip().splitlines()[-1] if r.stderr.strip() else ""

checks = [
    (run("forgets.py")[0], "croissant\n"),
    (run("orders.py")[0], "['flat white', 'croissant', 'tea']\nflat white\ncroissant\n['flat white', 'croissant', 'tea', 'hot chocolate']\n4 orders\nhot chocolate\n"),
    (run("shared_list.py")[0], "Today: ['flat white', 'croissant', 'tea']\nToday: ['flat white', 'croissant', 'tea']\nFresh: ['flat white', 'croissant', 'tea', 'scone']\n"),
    (run("mixed_up.py")[0], "Yes, we have a table at 8 pm.\n"),
    (run("message.py")[0], "user\nTable for two at 8 pm?\nNone\nno time given\n{'role': 'user', 'content': 'Table for three at 8 pm?'}\n"),
    (run("chat.py")[0], "3 messages\nTable for two at 8 pm?\nuser said: Any vegan dishes?\n"),
    (run("allergy.py")[0], "Sorry, the walnut brownie contains nuts.\n"),
    (run("big_table.py", "8\n")[0], "How many guests? Big dinner table. Please call ahead.\n"),
    (run("big_table.py", "2\n")[0], "How many guests? A cosy table for 2\n"),
    (run("big_table.py", "4\n")[0], "How many guests? Table for 4 is ready.\n"),
    (run("sitara_part2.py")[0], "Sitara: Sorry, the brownie has walnuts. Try the lemon cake?\nOrders: ['flat white']\n4 messages in the chat\n"),
    (run("broken/last_order.py")[1], "IndexError: list index out of range"),
    (run("broken/wrong_key.py")[1], "KeyError: 'text'"),
    (run("broken/no_indent.py")[1], "IndentationError: expected an indented block after 'if' statement on line 4"),
    (run("broken/one_equals.py")[1], "SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?"),
    (run("broken/guests_text.py", "8\n")[1], "TypeError: '>' not supported between instances of 'str' and 'int'"),
    # "change it and run again" variants shown in the lesson
    (run("", src=(HERE / "allergy.py").read_text().replace('dish = "walnut brownie"', 'dish = "lemon cake"').replace('["walnuts", "nuts", "chocolate"]', '["lemon", "flour", "milk"]'))[0], "It has milk. We have oat milk too.\n"),
    (run("", src=(HERE / "sitara_part2.py").read_text().replace("A walnut brownie. I'm allergic to nuts.", "And a walnut brownie, please."))[0], "Sitara: One walnut brownie, coming up.\nOrders: ['flat white', 'walnut brownie']\n4 messages in the chat\n"),
    (run("says_both.py")[0], "Sorry, the walnut brownie contains nuts.\nEnjoy your walnut brownie!\n"),
    (run("", src=(HERE / "broken/last_order.py").read_text().replace("orders[4]", "orders[3]"))[0], "4\nhot chocolate\n"),
    # remove-a-box: the allergy check taken out, the same message gets the brownie (shown red in the lesson)
    (run("", src=(HERE / "sitara_part2.py").read_text().replace('''if "nuts" in last and "walnuts" in contains:
    reply = "Sorry, the brownie has walnuts. Try the lemon cake?"
elif "brownie" in last:''', 'if "brownie" in last:'))[0], "Sitara: One walnut brownie, coming up.\nOrders: [\'flat white\', \'walnut brownie\']\n4 messages in the chat\n"),
    (run("orders_more.py")[0], "['flat white', 'scone', 'tea']\nTrue\n['flat white', 'scone']\nFalse\n"),
    (run("guest.py")[0], "{'name': 'Sophie', 'city': 'London', 'allergy': 'nuts', 'guests': 2}\nTrue\n4 keys\nSophie from London is allergic to nuts\n"),
    (run("case_check.py")[0], "False\nTrue\n"),
    (run("nested.py")[0], "['flat white', 'croissant', 'tea']\nflat white\nSophie has 3 orders\n"),
]
bad = [k for k, (got, want) in enumerate(checks) if got != want]
for k in bad: print("FAIL", k, repr(checks[k][0]), "!=", repr(checks[k][1]))
print("ALL", len(checks), "CHECKS PASS" if not bad else "")
sys.exit(1 if bad else 0)
