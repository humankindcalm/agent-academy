"""Runs agent.ask() with a fake model (no API key here) to prove the loop, tools and memory file work for real.
The model's words are scripted (class example); every tool call and memory.json change is real."""
import os, sys, types
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
fake = types.ModuleType("anthropic")
B = lambda **k: types.SimpleNamespace(**k)
script = [
    B(stop_reason="tool_use", content=[B(type="tool_use", id="t1", name="recall", input={"person": "Ella"})]),
    B(stop_reason="end_turn", content=[B(type="text", text="(class example) Same VPN error on your ThinkPad T14? Last time restarting the VPN app fixed it.")]),
]
class Msgs:
    def create(self, **kw): return script.pop(0)
fake.Anthropic = lambda: B(messages=Msgs())
sys.modules["anthropic"] = fake
sys.modules["dotenv"] = B(load_dotenv=lambda: None)
import memory, agent
memory.remember("Ella", "Laptop: ThinkPad T14")
memory.remember("Ella", "VPN error on Tuesday was fixed by restarting the VPN app")
msgs = [{"role": "user", "content": "Hi, it's Ella. My VPN won't connect."}]
print("Helpdesk:", agent.ask(msgs))
print("messages in short-term memory:", len(msgs))
os.remove(memory.MEMORY_PATH)
