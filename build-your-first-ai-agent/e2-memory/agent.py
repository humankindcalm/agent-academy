"""Episode 2: an IT helpdesk agent that remembers.  Run:  python agent.py
Short-term memory = the messages list (sent again on every call).
Long-term memory  = memory.json, read and written by two tools."""
import json

import anthropic
from dotenv import load_dotenv

from memory import remember, recall, REMEMBER_SCHEMA, RECALL_SCHEMA

load_dotenv()                   # reads ANTHROPIC_API_KEY from your .env file
client = anthropic.Anthropic()

MODEL = "claude-opus-5-5"
SYSTEM = (
    "You are the IT helpdesk for a small office. Before asking questions, call recall for the person. "
    "After solving something, call remember with one short useful fact. Never store passwords or private details."
)
TOOLS = {"remember": remember, "recall": recall}


def run_tool(name, tool_input):
    if name not in TOOLS:
        return f"Error: there is no tool called '{name}'. Tools: remember, recall."
    return json.dumps(TOOLS[name](**tool_input))


def ask(messages):
    """One turn of the agent loop. messages IS the short-term memory."""
    while True:
        response = client.messages.create(
            model=MODEL, max_tokens=16000, system=SYSTEM,
            tools=[REMEMBER_SCHEMA, RECALL_SCHEMA], messages=messages,
        )
        messages.append({"role": "assistant", "content": response.content})
        if response.stop_reason != "tool_use":
            return "".join(b.text for b in response.content if b.type == "text")
        results = []
        for block in response.content:
            if block.type == "tool_use":
                print(f"[tool: {block.name}({block.input})]")
                results.append({"type": "tool_result", "tool_use_id": block.id,
                                "content": run_tool(block.name, block.input)})
        messages.append({"role": "user", "content": results})


if __name__ == "__main__":
    messages = []               # a new chat = empty short-term memory
    while True:
        text = input("You: ").strip()
        if text.lower() in ("quit", "exit"):
            break
        messages.append({"role": "user", "content": text})
        print("Helpdesk:", ask(messages))
