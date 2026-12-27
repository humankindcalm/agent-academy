"""Build Your Own Personal AI Assistant.  Run:  python assistant.py
Claude decides which tool to use. Our code runs the tool and enforces the rules."""
import json

import anthropic
from dotenv import load_dotenv

import tools

load_dotenv()                   # reads ANTHROPIC_API_KEY from your .env file
client = anthropic.Anthropic()

MODEL = "claude-opus-5-6"
MAX_STEPS = 10                  # stop condition: never loop forever
TODAY = "2026-12-28"
SYSTEM = (f"You are the personal assistant of Maya, operations lead at an online shop. Today is {TODAY}. "
          "Use the tools. Draft replies but never send without Maya's approval. You cannot delete anything.")
TASK = ("Sort my inbox into Urgent, Today and Later, plan my day around my meetings, "
        "add tasks, and draft replies to anything urgent.")
RUN = {"read_inbox": tools.read_inbox, "get_calendar": tools.get_calendar, "add_task": tools.add_task,
       "draft_reply": tools.draft_reply, "send_email": tools.send_email}


def run_tool(name, tool_input):
    if name not in RUN:         # guard: the model asked for a tool that does not exist
        return f"Error: there is no tool called '{name}'. Tools: {', '.join(RUN)}."
    return json.dumps(RUN[name](**tool_input))


def run_assistant(task):
    messages = [{"role": "user", "content": task}]
    for step in range(1, MAX_STEPS + 1):
        response = client.messages.create(model=MODEL, max_tokens=16000, system=SYSTEM,
                                          tools=tools.TOOLS, messages=messages)
        messages.append({"role": "assistant", "content": response.content})
        if response.stop_reason != "tool_use":       # Claude is finished
            return "".join(b.text for b in response.content if b.type == "text")
        results = []
        for block in response.content:
            if block.type == "tool_use":
                print(f"[step {step}] {block.name}({block.input})")
                results.append({"type": "tool_result", "tool_use_id": block.id,
                                "content": run_tool(block.name, block.input)})
        messages.append({"role": "user", "content": results})
    return f"Stopped after {MAX_STEPS} steps (safety limit)."


if __name__ == "__main__":
    print(run_assistant(TASK))
