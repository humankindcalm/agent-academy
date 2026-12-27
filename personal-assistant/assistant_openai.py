"""Build Your Own Personal AI Assistant, OpenAI API version.  Run:  python assistant_openai.py
The model decides which tool to use. Our code runs the tool and enforces the rules."""
import json

import openai
from dotenv import load_dotenv

import tools

load_dotenv()                   # reads OPENAI_API_KEY from your .env file
client = openai.OpenAI()

MODEL = "gpt-6.1-terra"          # a GPT model: to verify against OpenAI's models list on build day
MAX_STEPS = 10                  # stop condition: never loop forever
TODAY = "2026-12-28"
SYSTEM = (f"You are the personal assistant of Maya, operations lead at an online shop. Today is {TODAY}. "
          "Use the tools. Draft replies but never send without Maya's approval. You cannot delete anything.")
TASK = ("Sort my inbox into Urgent, Today and Later, plan my day around my meetings, "
        "add tasks, and draft replies to anything urgent.")
RUN = {"read_inbox": tools.read_inbox, "get_calendar": tools.get_calendar, "add_task": tools.add_task,
       "draft_reply": tools.draft_reply, "send_email": tools.send_email}
TOOLS = [{"type": "function", "function": {"name": t["name"], "description": t["description"],
          "parameters": t["input_schema"]}} for t in tools.TOOLS]   # same tools, OpenAI format


def run_tool(name, tool_input):
    if name not in RUN:         # guard: the model asked for a tool that does not exist
        return f"Error: there is no tool called '{name}'. Tools: {', '.join(RUN)}."
    return json.dumps(RUN[name](**tool_input))


def run_assistant(task):
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": task}]
    for step in range(1, MAX_STEPS + 1):
        response = client.chat.completions.create(model=MODEL, tools=TOOLS, messages=messages)
        message = response.choices[0].message
        messages.append(message)
        if not message.tool_calls:                    # the model is finished
            return message.content
        for call in message.tool_calls:
            args = json.loads(call.function.arguments)
            print(f"[step {step}] {call.function.name}({args})")
            messages.append({"role": "tool", "tool_call_id": call.id,
                             "content": run_tool(call.function.name, args)})
    return f"Stopped after {MAX_STEPS} steps (safety limit)."


if __name__ == "__main__":
    print(run_assistant(TASK))
