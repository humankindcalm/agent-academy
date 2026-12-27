"""TEST STUB: runs assistant_openai.py through the REAL OpenAI SDK, but answers HTTP requests
with scripted replies (no network, no model). Checks the loop, the tool format and the gate."""
import json, os, sys
import httpx2 as httpx, openai
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # run from the project folder:  python expected/stub_run_openai.py
os.environ.setdefault("OPENAI_API_KEY", "sk-dummy")   # a fake key so the file loads; nothing is sent (the replies below are scripted)
import assistant_openai as a

SCRIPT = [("read_inbox", {"limit": 20}), ("draft_reply", {"email_id": 3, "text": "Hi Tom, please tell the 15 customers their parcels are 2 days late. Maya"}),
          ("send_email", {"draft_id": 1}), None]
seen = []

def handler(request):
    body = json.loads(request.content)
    seen.append(body)
    step = SCRIPT[len(seen) - 1]
    if step is None:
        msg = {"role": "assistant", "content": "(scripted) Draft 1 is saved but NOT sent, because you said no."}
    else:
        msg = {"role": "assistant", "content": None, "tool_calls": [{"id": f"call_{len(seen)}", "type": "function",
               "function": {"name": step[0], "arguments": json.dumps(step[1])}}]}
    return httpx.Response(200, json={"id": "stub", "object": "chat.completion", "created": 0, "model": a.MODEL,
                                     "choices": [{"index": 0, "message": msg, "finish_reason": "stop"}]})

a.client = openai.OpenAI(api_key="sk-dummy", http_client=httpx.Client(transport=httpx.MockTransport(handler)))
print(a.run_assistant(a.TASK))
print(f"(stub checks: {len(seen)} requests; tools sent = {[t['function']['name'] for t in seen[0]['tools']]}; "
      f"last request has {sum(m.get('role') == 'tool' for m in seen[-1]['messages'])} tool results)")
