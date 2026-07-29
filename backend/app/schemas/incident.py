from pydantic import BaseModel
from datetime import datetime


class Incident(BaseModel):

    incident_id: int

    title: str

    description: str

    severity: str

    confidence: float

    status: str

    source_ip: str | None = None

    destination_ip: str | None = None

    alerts: int

    first_seen: datetime

    last_seen: datetime

    mitre_technique: str | None = None

    mitre_name: str | None = None

    mitre_tactic: str | None = None