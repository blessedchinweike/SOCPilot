import json

from app.collectors.wazuh import normalize_wazuh_alert

with open("sample_data/ssh_bruteforce.json", "r") as f:
    alert = json.load(f)

event = normalize_wazuh_alert(alert)

print(event.model_dump())