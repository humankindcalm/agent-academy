"""Episode 1: a tiny AI agent = model + tool + loop.  Run:  python agent.py"""
import json

import anthropic
from dotenv import load_dotenv

from tools import get_menu, GET_MENU_SCHEMA

load_dotenv()                   # reads ANTHROPIC_API_KEY from your .env file
client = anthropic.Anthropic()  # the SDK picks up the key automatically

MODEL = "claude-opus-5-5"
QUESTION = "Which vegetarian dishes can I order at Kai's Cafe tonight, and how much are they?"

# The tools our program actually has. The model can only ASK; our code does the work.
TOOLS = {"get_menu": get_menu}


def run_tool(name, tool_input):
    """Run the tool the model asked for. Unknown name? Tell the model, don't crash."""
    if name not in TOOLS:
        return f"Error: there is no tool called '{name}'. The only tool is: get_menu."
    return json.dumps(TOOLS[name](**tool_input))


messages = [{"role": "user", "content": QUESTION}]

while True:  # the loop
    response = client.messages.create(
        model=MODEL,
        max_tokens=16000,
        tools=[GET_MENU_SCHEMA],
        messages=messages,
    )
    if response.stop_reason != "tool_use":
        break  # the model has its final answer

    # Keep the model's turn (including its tool request) in the conversation.
    messages.append({"role": "assistant", "content": response.content})

    # Run every tool it asked for and send the results back in ONE user message.
    results = []
    for block in response.content:
        if block.type == "tool_use":
            print(f"[model asked for tool: {block.name}({block.input})]")
            results.append({
                "type": "tool_result",
                "tool_use_id": block.id,  # must match the request's id
                "content": run_tool(block.name, block.input),
            })
    messages.append({"role": "user", "content": results})

# Print the final answer (only the text parts).
print("".join(block.text for block in response.content if block.type == "text"))
