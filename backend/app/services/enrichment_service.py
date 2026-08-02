from sqlalchemy.orm import Session

from app.models.enrichment import Enrichment

from app.services.ioc_service import IOCService

from app.providers.provider_manager import ProviderManager
from app.models.incident_memory import IncidentMemory
from app.models.enrichment import Enrichment

class EnrichmentService:

    @staticmethod
    def enrich(
        db: Session,
        incident,
    ):

        stored = []

        indicators = IOCService.extract(
            incident
        )

        for indicator in indicators:

            results = ProviderManager.lookup(
                indicator
            )

            for result in results:

                enrichment = Enrichment(

                    incident_id=incident.id,

                    indicator=result["indicator"],

                    indicator_type=indicator["type"],

                    provider=result["provider"],

                    risk=result.get(
                        "risk",
                        "Unknown",
                    ),

                    confidence=result.get(
                        "confidence",
                        0,
                    ),

                    summary=result.get(
                        "summary",
                        "",
                    ),

                    raw_response=str(
                        result.get(
                            "raw",
                            {},
                        )
                    ),

                )

                db.add(enrichment)

                stored.append(enrichment)

        db.flush()

        return stored

    @staticmethod
    def get_related(db, incident):

        return (
            db.query(IncidentMemory)
            .filter(
                IncidentMemory.source_ip == incident.source_ip
        )
        .all()
    )

    @staticmethod
    def get_by_incident(
        db,
        incident_id: int,
    ):

        return (
            db.query(Enrichment)
            .filter(
                Enrichment.incident_id == incident_id
            )
            .all()
        )