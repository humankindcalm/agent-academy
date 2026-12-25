# An online shop's customer-message pipeline: a WORKFLOW.
# Fixed steps, written by the engineer. No AI yet.
import re

ORDERS = {  # stand-in for the orders database
    "1042": "delivered",
    "1043": "shipped",
    "1044": "packing",
}

def find_order_id(text):
    """Step 1: find a 4-digit order number in the message."""
    match = re.search(r"\b\d{4}\b", text)
    return match.group() if match else None

def look_up(order_id):
    """Step 2: read the order's status from the database."""
    return ORDERS[order_id]

def handle(text):
    """Step 3: reply with the status, or send it to a person."""
    order_id = find_order_id(text)
    if order_id is None:
        return "TO A PERSON: " + text
    return f"Order {order_id} is {look_up(order_id)}."

if __name__ == "__main__":
    messages = [
        "Where is order 1043?",
        "Status of 1044 please",
        "hello???",
    ]
    for m in messages:
        print(handle(m))
