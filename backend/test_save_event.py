import json

from app.collectors.wazuh import normalize_wazuh_alert
from app.db.database import SessionLocal
from app.services.event_service import save_event


db = SessionLocal()

with open("sample_data/ssh_bruteforce.json") as f:
    alert = json.load(f)

event = normalize_wazuh_alert(alert)

saved = save_event(db, event)

print(saved.id)
print(saved.description)
