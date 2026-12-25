# The same pipeline, plus ONE routing step at the front.
# In production, route() is one LLM call. Here it is a simple stand-in.
from support_workflow import handle

def route(text):
    """Sort each message: refund, or status question?"""
    t = text.lower()
    if any(w in t for w in ["refund", "money back", "broken", "damaged"]):
        return "refund"
    return "status"

approval_queue = []  # refunds wait here for a person's yes

def handle_v2(text):
    if route(text) == "refund":
        approval_queue.append(text)
        return "REFUND -> waiting for a person's yes"
    return handle(text)

if __name__ == "__main__":
    for m in ["Where is order 1043?",
              "Order 1042 arrived broken. I want my money back."]:
        print(handle_v2(m))
    print("Approval queue:", len(approval_queue))
