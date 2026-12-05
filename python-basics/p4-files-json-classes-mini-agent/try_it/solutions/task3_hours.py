def hours_tool(day):
    hours = {"monday": "8am to 6pm", "sunday": "10am to 4pm"}
    return hours[day]


def reply(message):
    words = message.lower().split()
    if words[0] == "hours":
        try:
            return f"We're open {hours_tool(words[1])} on {words[1]}."
        except KeyError:
            return f"Sorry, I don't have the hours for {words[1]}."
    return "I can tell you our hours."


for message in ["hours sunday", "hours friday"]:
    print("You:", message)
    print("Sitara:", reply(message))
