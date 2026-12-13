"""The same question with NO tool. The model has never seen Kai's menu, so it can only guess."""
import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=16000,
    messages=[{"role": "user", "content": "Which vegetarian dishes can I order at Kai's Cafe tonight, and how much are they?"}],
)
print("".join(block.text for block in response.content if block.type == "text"))
