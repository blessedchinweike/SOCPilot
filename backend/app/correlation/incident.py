from dataclasses import dataclass
from typing import List

from app.correlation.models import AlertEvent


@dataclass
class Incident:

    incident_id: int

    title: str

    severity: str

    source_ip: str

    status: str

    confidence: int

    mitre_technique: str

    mitre_name: str

    mitre_tactic: str

    alerts: List[AlertEvent]