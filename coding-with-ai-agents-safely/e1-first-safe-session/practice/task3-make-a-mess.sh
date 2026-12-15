#!/bin/bash
# Task 3: makes the same "mess" as the lesson (run inside your copy of cafe-orders, after a commit)
python3 - <<'PY'
s = open('orders.py').read()
s = s.replace('"""Take a voucher (in pounds) off a price."""', '"""Take a voucher off a price (refactored by the agent)."""')
s = s.replace("return max(0.0, round(price - voucher, 2))", "return price - voucher").replace("return round(price - voucher, 2)", "return price - voucher")
open('orders.py', 'w').write(s)
open('README.md', 'a').write("\nTODO: rewrite everything in one file.\n")
open('scratch.py', 'w').write("# the agent's scratch file\nprint('trying things')\n")
PY
echo "Mess made. Now: git status"
