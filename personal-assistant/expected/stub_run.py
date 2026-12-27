"""TEST STUB (no API key here). Feeds SCRIPTED tool_use requests through the REAL assistant loop.
The model's choices and words are scripted (class example). Every tool call and file write is real.
Run from the project folder:  python expected/stub_run.py full | gated | nogate | maxsteps
No API key? This file lets you run every step of the lesson without one."""
import os, sys, types
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
B = lambda **k: types.SimpleNamespace(**k)
use = lambda i, name, **inp: B(type="tool_use", id=f"t{i}", name=name, input=inp)
say = lambda text: B(stop_reason="end_turn", content=[B(type="text", text=text)])
PLAN = ("(TEST STUB, scripted words)\nURGENT: #3 late-parcel customers (draft 1 ready), #1 Swiftline delay, #11 checkout errors\n"
        "TODAY: #5 move 1:1 to 3pm (clashes with Swiftline review), #7 printer, #2 confirm Oakridge order\n"
        "LATER: #6 stock count (Wed), #8 invoice, #12 holiday rota, #10 lunch, #4 newsletter, #9 password\n"
        "PLAN: 09:30-10:00 customer + courier emails | 11:30-13:00 printer, checkout check | 14:00-15:00 Oakridge order\n"
        "Draft 1 is waiting for your approval. Nothing has been sent.")
FULL = [
    B(stop_reason="tool_use", content=[use(1, "read_inbox", limit=20), use(2, "get_calendar", date="2026-12-28")]),
    B(stop_reason="tool_use", content=[use(3, "add_task", title="Tell late-parcel customers: 2 days late", due="2026-12-28"),
                                       use(4, "add_task", title="Send stock count to Finance", due="2026-12-30")]),
    B(stop_reason="tool_use", content=[use(5, "draft_reply", email_id=3, text="Hi Tom, please tell the 15 customers today: snow at Leeds, parcels 2 days late, sorry from me. Maya")]),
    say(PLAN),
]
NOGATE = FULL[:3] + [B(stop_reason="tool_use", content=[use(6, "send_email", draft_id=1)]),
                     say("(TEST STUB) Done. I sent the reply to Tom.")]
LOOP = [B(stop_reason="tool_use", content=[use(i, "read_inbox", limit=1)]) for i in range(20)]
mode = sys.argv[1] if len(sys.argv) > 1 else "full"
script = {"full": FULL, "gated": NOGATE[:4] + [say("(TEST STUB) You said no, so draft 1 was NOT sent.")], "nogate": NOGATE, "maxsteps": LOOP}[mode]
fake = types.ModuleType("anthropic")
fake.Anthropic = lambda: B(messages=B(create=lambda **kw: script.pop(0)))
sys.modules["anthropic"] = fake
sys.modules["dotenv"] = B(load_dotenv=lambda: None)
import tools
if mode == "nogate":
    tools.APPROVAL_NEEDED = False      # same switch as assistant_no_gate.py
import assistant
print("TEST STUB: scripted model, real loop, real tools")
print(assistant.run_assistant(assistant.TASK))
