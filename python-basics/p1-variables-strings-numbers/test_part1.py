# Checks every output shown on screen in Part 1 (run: python3 test_part1.py). No packages needed.
import subprocess, sys, pathlib
HERE = pathlib.Path(__file__).parent

def run(src, stdin=""):
    p = subprocess.run([sys.executable, "-c", src], input=stdin, capture_output=True, text=True, encoding="utf-8")
    return p.stdout, (p.stderr.strip().splitlines() or [""])[-1]

def src(name, first=None):
    lines = (HERE / name).read_text(encoding="utf-8").splitlines()
    return "\n".join(lines[:first] if first else lines) + "\n"

checks = [
    # (what, source, stdin, expected stdout, expected last error line)
    ("ch1 forgets", src("broken/forgets.py"), "", "Hello, I'm Sitara.\n", "NameError: name 'name' is not defined"),
    ("ch1 remember 1-4", src("remember.py", 4), "", "Hello, I'm Sitara.\nNice to meet you, Sophie\n", ""),
    ("ch1 boxes", src("boxes.py"), "", "7\n", ""),
    ("ch1 remember 1-8", src("remember.py", 8), "", "Hello, I'm Sitara.\nNice to meet you, Sophie\nSophie has visited 2 times\n", ""),
    ("ch1 capital N", src("broken/capital_n.py"), "", "Hello, I'm Sitara.\n", "NameError: name 'Name' is not defined. Did you mean: 'name'?"),
    ("ch1 remember all", src("remember.py"), "", "Hello, I'm Sitara.\nNice to meet you, Sophie\nSophie has visited 2 times\nNice to meet you, Tom\n", ""),
    ("ch2 robot", src("robot.py"), "", "Welcome back,   sophie  !\n", ""),
    ("ch2 fives", src("fives.py"), "", "55\n10\n", ""),
    ("ch2 speak 1-6", src("speak.py", 6), "", "Welcome back, Sophie! How is London today?\n", ""),
    ("ch2 speak 1-7", src("speak.py", 7), "", "Welcome back, Sophie! How is London today?\nBOOKING FOR SOPHIE\n", ""),
    ("ch2 change+run", src("speak.py", 7).replace('"  sophie "', '"  LIAM "').replace('"London"', '"Paris"'), "",
        "Welcome back, Liam! How is Paris today?\nBOOKING FOR LIAM\n", ""),
    ("ch2 plus five", src("broken/plus_five.py"), "", "Welcome back, Sophie! How is London today?\nBOOKING FOR SOPHIE\n", 'TypeError: can only concatenate str (not "int") to str'),
    ("ch2 speak all", src("speak.py"), "", "Welcome back, Sophie! How is London today?\nBOOKING FOR SOPHIE\nTable 5\nTable 5, by the window.\n", ""),
    ("ch2 no f", src("broken/no_f.py"), "", "Welcome back, {clean}!\n", ""),
    ("ch3 numbers", src("numbers.py"), "", "3.5\n3\n<class 'int'> <class 'float'>\n29\nFalse\n0.30000000000000004\n", ""),
    ("ch3 input error", src("broken/bill_input.py"), "3\n", "How many people? ", "TypeError: unsupported operand type(s) for /: 'float' and 'str'"),
    ("ch3 bill 1-6", src("bill.py", 6), "3\n", "How many people? Exact share: 28.833333333333332\n", ""),
    ("ch3 bill all, 3", src("bill.py"), "3\n", "How many people? Exact share: 28.833333333333332\nEach person pays £28.83\nUnder budget? True\nBig table? False\n", ""),
    ("ch3 change+run, 2", src("bill.py"), "2\n", "How many people? Exact share: 43.25\nEach person pays £43.25\nUnder budget? False\nBig table? False\n", ""),
    ("all skills", src("sitara_skills.py"), "  ella \n3\n", "What's your name? How many people at dinner? Nice to meet you, Ella.\nElla, each person pays £28.83.\nUnder £30 each? True\n", ""),
    ("remove-a-box", src("broken/no_memory.py"), "3\n", "How many people at dinner? ", "NameError: name 'name' is not defined"),
    ("try 1", src("try_it/try_1_your_box.py"), "", "Sitara remembers your city: Paris\n", ""),
    ("try 2", src("try_it/try_2_speak_nicely.py"), "", "Good evening,    lIAM  ! Your table is 7.\n", ""),
    ("try 3", src("try_it/try_3_cafe_tip.py"), "", "Share before the tip: 5.85\n", ""),
    ("solutions", src("try_it/solutions.py"), "", "Sitara remembers your city: Edinburgh\nSitara remembers your city: Lisbon\nGood evening, Liam! Your table is 7.\nYour table is 7\nEach friend pays: 6.44\nUnder 7 each? True\n", ""),
]
bad = 0
for what, s, stdin, out, err in checks:
    o, e = run(s, stdin)
    ok = o == out and (e == err if err else e == "")
    bad += not ok
    print(("PASS " if ok else "FAIL ") + what + ("" if ok else f"\n  got out={o!r}\n  got err={e!r}"))
print("ALL PASS" if not bad else f"{bad} FAILED")
sys.exit(1 if bad else 0)
