from dataclasses import dataclass
from datetime import datetime

@dataclass
class AlertEvent:
    timestamp: datetime
    source_ip: str
    destination_ip: str
    rule_id: str
    rule_level: int
    description: str
    agent_name: str