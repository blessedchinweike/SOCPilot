from dataclasses import dataclass
from typing import List


@dataclass
class ResponseAction:
    name: str
    description: str
    automated: bool = False


@dataclass
class ResponsePlan:
    incident_id: int
    risk: str
    confidence: float
    actions: List[ResponseAction]
    reason: str