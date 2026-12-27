"""Creates invented class example data for Maya, operations lead at "Pebblewick Home" (an online shop).
Run:  python make_test_data.py   ->  inbox.json, calendar.json, tasks.db (and a fresh start: no drafts, nothing sent)
Run it again any time to reset the test day."""
import json
import os
import sqlite3

TODAY = "2026-12-28"

EMAILS = [
    (1, "Swiftline Couriers", "Delay: 40 parcels stuck at Leeds depot", "Snow at our Leeds depot. 40 of your parcels will arrive 2 days late."),
    (2, "Oakridge Ceramics", "Price change from 1 January", "Our mug prices go up 8% from 1 January. Please confirm your next order by Friday."),
    (3, "Customer Care (Tom)", "ESCALATION: 15 customers asking where their parcels are", "15 customers have emailed about late orders. Their parcels are among the 40 stuck at the Leeds depot. What do we tell them today?"),
    (4, "Retail Weekly", "Newsletter: 10 trends for 2027", "This week's top stories in online retail."),
    (5, "Daniel Price", "Can we move our 1:1 to 3pm?", "Something came up at 11. Does 3pm work for you?"),
    (6, "Finance (Sophie)", "Month-end stock count due Wednesday", "Please send the warehouse stock count by Wednesday 5pm."),
    (7, "Warehouse (Marco)", "Packing station 2 printer broken", "Label printer on station 2 is down. We are using station 3 for now."),
    (8, "Bergmann Logistik", "Invoice #EU-7731", "Attached is our December invoice for EU shipping."),
    (9, "IT Helpdesk", "Password reset reminder", "Your password expires in 14 days."),
    (10, "Claire Dubois", "Lunch next week?", "Free for lunch some day next week?"),
    (11, "Shopfront Platform", "Checkout errors last night", "12 customers saw a checkout error between 2am and 3am. Fixed now."),
    (12, "HR (James)", "Holiday rota for January", "Please fill in your January holiday dates when you can."),
]

MEETINGS = [
    ("09:00", "09:30", "Daily stand-up with warehouse"),
    ("10:00", "11:00", "Supplier call: Oakridge Ceramics"),
    ("11:00", "11:30", "1:1 with Daniel Price"),
    ("13:00", "14:00", "Q1 planning with Finance"),
    ("15:00", "15:30", "Courier review: Swiftline"),
    ("16:30", "17:00", "Customer care catch-up"),
]

emails = [{"id": i, "from": f, "subject": s, "body": b, "date": TODAY} for i, f, s, b in EMAILS]
with open("inbox.json", "w", encoding="utf-8") as f:
    json.dump(emails, f, indent=2)

calendar = {TODAY: [{"start": a, "end": b, "title": t} for a, b, t in MEETINGS]}
with open("calendar.json", "w", encoding="utf-8") as f:
    json.dump(calendar, f, indent=2)

db = sqlite3.connect("tasks.db")
db.execute("DROP TABLE IF EXISTS tasks")
db.execute("CREATE TABLE tasks (id INTEGER PRIMARY KEY, title TEXT, due TEXT, done INTEGER DEFAULT 0)")
db.execute("INSERT INTO tasks (title, due) VALUES ('Fill in January holiday rota', '2027-01-08')")
db.commit()
db.close()

for name in ("drafts.json", "sent.json"):    # a fresh test day: no drafts, nothing sent
    if os.path.exists(name):
        os.remove(name)

print(f"inbox.json: {len(emails)} emails")
print(f"calendar.json: {len(MEETINGS)} meetings on {TODAY}")
print("tasks.db: 1 task to start with")
print("drafts.json, sent.json: cleared (fresh start)")
