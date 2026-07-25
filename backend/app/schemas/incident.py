from pydantic import BaseModel


class Incident(BaseModel):
    incident_id: int

    title: str

    severity: str

    confidence: int

    status: str

    source_ip: str

    alerts: int

    mitre_technique: str

    mitre_name: str

    mitre_tactic: str