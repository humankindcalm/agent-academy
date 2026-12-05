#!/bin/sh
# Runs every Part 4 demo in a fresh folder named python-basics and prints the real outputs.
# Usage: sh run_all.sh   (needs python3; no installs, standard library only)
SRC=$(cd "$(dirname "$0")" && pwd)
RUN=$(mktemp -d)/python-basics; mkdir -p "$RUN"; cp "$SRC"/*.py "$SRC"/try_it/solutions/*.py "$RUN"/; cd "$RUN"
show() { echo; echo "### $1"; echo '```'; shift; "$@" 2>&1 | sed "s#$RUN#.../python-basics#g"; echo '```'; }
show "notes.py (line 4 uses \"w\")" python3 -I notes.py
sed '4s/"w"/"a"/' notes.py > notes_a.py
show "notes.py changed: line 4 \"w\" -> \"a\", run again" python3 -I notes_a.py
cp load_memory.py fixed_load.py; cp broken_load.py load_memory.py
show "Ella's first load_memory.py = broken_load.py (before memory.json exists)" python3 -I load_memory.py
cp fixed_load.py load_memory.py
show "load_memory.py with try/except, first run (no file yet)" python3 -I load_memory.py
show "save_memory.py" python3 -I save_memory.py
show "memory.json on disk" cat memory.json
show "load_memory.py again (file exists)" python3 -I load_memory.py
cp agent.py fixed_agent.py; cp broken_self.py agent.py
show "Ella's agent.py so far = broken_self.py: remember() without self" python3 -I agent.py
cp fixed_agent.py agent.py
show "agent.py" python3 -I agent.py
sed 's/^helper = sitara$/helper = Agent("Helper")/' agent.py > agent_two.py
show "agent.py changed: helper = Agent(\"Helper\"), run again" python3 -I agent_two.py
cp mini_agent.py fixed_mini.py; cp broken_indent.py mini_agent.py
show "Ella's mini_agent.py = broken_indent.py: save() body not indented" python3 -I mini_agent.py
cp fixed_mini.py mini_agent.py
rm -f dinner_memory.json
show "mini_agent.py, run 1 (no memory file yet)" python3 -I mini_agent.py
show "dinner_memory.json on disk" cat dinner_memory.json
sed 's/"price sushi"\]/"price sushi", "price pasta"]/' mini_agent.py > mini_agent_b.py
show "mini_agent.py changed: add \"price pasta\", run 2" python3 -I mini_agent_b.py
rm -f dinner_memory.json; sed 's/^sitara.save()$/# sitara.save()/' mini_agent.py > mini_nosave.py
python3 -I mini_nosave.py > /dev/null
show "Remove-a-box: sitara.save() removed, run twice, second run shown" python3 -I mini_nosave.py
show "Try it 1: task1_orders.py" python3 -I task1_orders.py
show "Try it 2: task2_forget.py" python3 -I task2_forget.py
show "Try it 3: task3_hours.py" python3 -I task3_hours.py
echo; echo "python: $(python3 --version)"
