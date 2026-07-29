from sqlalchemy.orm import Session

from app.ai.investigation_ai import InvestigationAI
from app.models.investigation import Investigation
from app.services.threat_intel import ThreatIntelService
from app.services.memory_service import MemoryService

class InvestigationService:

    @staticmethod
    def investigate(
        db: Session,
        incident,
    ):

        # Check if an investigation already exists
        existing = (
            db.query(Investigation)
            .filter(
                Investigation.incident_id == incident.id
            )
            .first()
        )

        if existing:
            return existing

        # Retrieve Threat Intelligence
        intel = ThreatIntelService.lookup(
            incident.source_ip
        )

        # Run AI Investigation
        ai = InvestigationAI.investigate(
            incident=incident,
            threat_intel=intel,
        )

        # Save Investigation
        investigation = Investigation(
            incident_id=incident.id,
            risk=ai.get(
                "risk",
                "Unknown",
            ),
            confidence=ai.get(
                "confidence",
                incident.confidence,
            ),
            summary=ai.get(
                "summary",
                "",
            ),
            impact=ai.get(
                "impact",
                "",
            ),
            recommendations="\n".join(
                ai.get(
                    "recommendations",
                    [],
                )
            ),
        )

        db.add(investigation)
        db.commit()
        db.refresh(investigation)

        return investigation