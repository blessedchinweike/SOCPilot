from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class NormalizedEvent(BaseModel):
    source: str
    timestamp: datetime

    agent_name: str

    rule_id: str
    rule_level: int
    description: str

    source_ip: Optional[str] = None

    mitre_technique: Optional[str] = None

    raw_event: dict