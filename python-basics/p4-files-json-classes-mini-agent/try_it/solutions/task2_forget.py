class Agent:
    def __init__(self, name):
        self.name = name
        self.memory = {}

    def remember(self, key, value):
        self.memory[key] = value

    def forget(self, key):
        self.memory.pop(key, None)

    def reply(self, key):
        if key in self.memory:
            return f"{self.name}: Your {key} is {self.memory[key]}."
        return f"{self.name}: I don't know your {key} yet."


sitara = Agent("Sitara")
sitara.remember("drink", "tea")
print(sitara.reply("drink"))
sitara.forget("drink")
print(sitara.reply("drink"))
sitara.forget("city")
