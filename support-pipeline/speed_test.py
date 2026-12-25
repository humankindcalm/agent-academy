# How fast is a workflow? 10,000 messages, timed.
import time
from support_workflow import handle

start = time.perf_counter()
for i in range(10_000):
    handle("Where is order 1043?")
ms = (time.perf_counter() - start) * 1000
print(f"10,000 messages in {ms:.0f} ms")
