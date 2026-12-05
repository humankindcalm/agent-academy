"""Runs every Part 3 demo with python3 and checks the real output the lesson shows.
Usage: python3 test_part3.py   (from this folder; no internet, no API key, standard library only)"""
import subprocess, sys, signal, os, time
HERE = os.path.dirname(os.path.abspath(__file__))

def run(name, stdin=""):
    p = subprocess.run([sys.executable, os.path.join(HERE, name)], input=stdin, capture_output=True, text=True, cwd=HERE)
    return p.stdout, p.stderr

def last(err):
    return err.strip().splitlines()[-1]

ok = 0
def check(cond, label):
    global ok
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: sys.exit(1)
    ok += 1

out, _ = run("one_order.py")
check(out == "Serving: flat white\nSitara is done.\n", "one_order.py serves one order only")
out, _ = run("serve_orders.py")
check(out.count("Serving:") == 6 and "Table 3 is ready" in out and "Table 4" not in out and "Cooking: cake | left: 0" in out
      and "Kitchen closed. Goodnight!" in out and "Serving: soup" not in out, "serve_orders.py: for, range, while, break")
out, _ = run("two_prices.py")
check("Tea is now: 2.7\nTea and cake: 5.6" in out, "two_prices.py shows two prices for one tea")
out, _ = run("show_price.py")
check(out == "2.5\nTotal: None\n", "show_price.py: print is not return")
out, _ = run("sitara_tool.py")
check(out == "Tea: 2.5\nBill: 6.2\nTool price says: 4.2\n", "sitara_tool.py: price, bill, TOOLS")
out, _ = run("teas.py", "2\n")
check(out == "How many teas? Total: 5.0\n", "teas.py: int(input())")
out, _ = run("safe_digits.py")
check("Sorry, please type the number in digits, like 2." in out and "1 x porridge: £4.20" in out, "safe_digits.py: ValueError caught")
out, _ = run("safe_orders.py")
check(out.splitlines() == ["Sitara: 2 x tea: £5.00", "Sitara: Sorry, please type the number in digits, like 2.",
      "Sitara: Sorry, we don't have pizza tonight.", "Sitara: 1 x porridge: £4.20", "Every guest got a reply."], "safe_orders.py: every guest gets a reply")

broken = {"broken/indent_error.py": "IndentationError: expected an indented block after 'for' statement on line 3",
          "broken/missing_arg.py": "TypeError: price() missing 1 required positional argument: 'item'",
          "broken/crash_two.py": "ValueError: invalid literal for int() with base 10: 'two'",
          "broken/name_error.py": "NameError: name 'prise' is not defined. Did you mean: 'price'?",
          "broken/five_plus_five.py": "TypeError: can only concatenate str (not \"int\") to str",
          "broken/only_value_error.py": "KeyError: 'pizza'"}
for f, want in broken.items():
    _, err = run(f)
    check(last(err) == want, f + " -> " + want)
_, err = run("broken/input_string.py", "2\n")
check(last(err) == "TypeError: can't multiply sequence by non-int of type 'float'", "broken/input_string.py -> input is text")

# the endless loop, stopped safely with Ctrl+C (SIGINT)
p = subprocess.Popen([sys.executable, os.path.join(HERE, "broken/forever.py")], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
time.sleep(0.5); p.send_signal(signal.SIGINT); out, err = p.communicate()
check(out.count("Cooking: soup | left: 3") > 1000 and last(err) == "KeyboardInterrupt", "broken/forever.py loops until Ctrl+C -> KeyboardInterrupt")
for f in ["try_it/task1_loops.py", "try_it/task2_tool.py", "try_it/task3_calm.py"]:
    _, err = run(f); check(err == "", f + " runs")
print("ALL", ok, "CHECKS PASS")
