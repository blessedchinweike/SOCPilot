from pydantic import BaseModel
from typing import Optional


class AlertCreate(BaseModel):
    agent_name: str
    rule_id: str
    rule_level: int
    description: str
    source_ip: Optional[str] = None
    destination_ip: Optional[str] = None
    mitre_technique: Optional[str] = None