import random
from datetime import datetime, timezone

from app.db.database import SessionLocal
from app.schemas.normalized_event import NormalizedEvent
from app.services.event_service import save_event

db = SessionLocal()

ATTACKS = [
    {
        "rule": "5710",
        "description": "Multiple SSH authentication failures",
        "mitre": "T1110",
    },
    {
        "rule": "31533",
        "description": "SQL Injection Attempt",
        "mitre": "T1190",
    },
    {
        "rule": "31103",
        "description": "Cross Site Scripting Attempt",
        "mitre": "T1190",
    },
    {
        "rule": "5501",
        "description": "Malware Detected",
        "mitre": "T1055",
    },
]

IPS = [
    "192.168.1.100",
    "192.168.1.101",
    "10.0.0.15",
    "172.16.0.25",
]

AGENTS = [
    "Ubuntu-Server",
    "Web-Server",
    "Database-Server",
    "Windows-Server",
]


for _ in range(100):

    attack = random.choice(ATTACKS)

    event = NormalizedEvent(
        source="Wazuh",
        timestamp=datetime.now(timezone.utc),
        agent_name=random.choice(AGENTS),
        rule_id=attack["rule"],
        rule_level=random.randint(5, 15),
        description=attack["description"],
        source_ip=random.choice(IPS),
        destination_ip=None,
        mitre_technique=attack["mitre"],
        raw_event={}
    )

    save_event(db, event)

db.close()

print("✅ 100 alerts inserted successfully.")