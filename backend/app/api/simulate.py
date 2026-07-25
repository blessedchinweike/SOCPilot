from datetime import datetime
import random

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.alert import Alert
from app.services.alert_service import AlertService
from app.websocket.manager import manager

router = APIRouter(
    prefix="/simulate",
    tags=["Simulation"],
)

ATTACKS = [
    {
        "rule_id": 5710,
        "rule_level": 12,
        "description": "SSH Brute Force Attempt",
        "mitre": "T1110",
    },
    {
        "rule_id": 31533,
        "rule_level": 15,
        "description": "PowerShell Suspicious Execution",
        "mitre": "T1059",
    },
    {
        "rule_id": 92044,
        "rule_level": 10,
        "description": "SQL Injection Attempt",
        "mitre": "T1190",
    },
    {
        "rule_id": 100002,
        "rule_level": 8,
        "description": "Privilege Escalation Attempt",
        "mitre": "T1068",
    },
]


@router.post("/alert")
async def simulate_alert(
    db: Session = Depends(get_db),
):
    attack = random.choice(ATTACKS)

    alert = Alert(
        source="simulation",
        timestamp=datetime.utcnow(),
        agent_name="SOCPilot Simulator",
        rule_id=attack["rule_id"],
        rule_level=attack["rule_level"],
        description=attack["description"],
        source_ip=f"192.168.1.{random.randint(10,250)}",
        destination_ip="10.0.0.5",
        mitre_technique=attack["mitre"],
        raw_json="{}",
    )

    saved_alert = AlertService.create_alert(
        db=db,
        alert=alert,
    )

    await manager.broadcast(
        {
            "type": "new_alert",
            "message": saved_alert.description,
            "source_ip": saved_alert.source_ip,
            "severity": saved_alert.rule_level,
            "time": datetime.now().strftime("%H:%M:%S"),
        }
    )

    return saved_alert