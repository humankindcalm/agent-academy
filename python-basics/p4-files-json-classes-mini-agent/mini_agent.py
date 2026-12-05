import json


def price_tool(dish):
    menu = {"soup": "£6.50", "pasta": "£12.00", "salad": "£9.00"}
    return menu[dish]


class DinnerAgent:
    def __init__(self, name, path):
        self.name = name
        self.path = path
        self.memory = self.load()

    def load(self):
        try:
            with open(self.path) as f:
                return json.loads(f.read())
        except FileNotFoundError:
            return {}

    def save(self):
        with open(self.path, "w") as f:
            f.write(json.dumps(self.memory))

    def reply(self, message):
        words = message.lower().split()
        if words[0] == "remember":
            self.memory[words[1]] = words[2]
            return f"Saved. Your {words[1]} is {words[2]}."
        if words[0] == "price":
            try:
                return f"The {words[1]} is {price_tool(words[1])}."
            except KeyError:
                return f"Sorry, {words[1]} is not on the menu."
        if words[0] == "my":
            return f"Your {words[1]} is {self.memory.get(words[1], 'not saved yet')}."
        return "I can remember, price, or tell you what I saved."


sitara = DinnerAgent("Sitara", "dinner_memory.json")
messages = ["my drink", "remember drink tea", "price soup", "price sushi"]

for message in messages:
    print("You:", message)
    print("Sitara:", sitara.reply(message))

sitara.save()
