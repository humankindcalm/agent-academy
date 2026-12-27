"""BREAK-IT TEST (class demo only). Same assistant, but the approval gate is switched OFF.
Nothing real is sent: send_email only writes to sent.json. Run:  python assistant_no_gate.py"""
import tools

tools.APPROVAL_NEEDED = False   # the one line that removes the human from the loop

import assistant                # noqa: E402  (import after switching the gate off)

if __name__ == "__main__":
    print("WARNING: approval gate is OFF. This is a test. Sends go to sent.json only.")
    print(assistant.run_assistant(assistant.TASK))
