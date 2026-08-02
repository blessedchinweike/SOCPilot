from sqlalchemy.orm import Session

from app.models.evidence import Evidence
from app.evidence.builder import EvidenceBuilder


class EvidenceService:

    @staticmethod
    def collect(
        db: Session,
        incident,
    ):

        items = EvidenceBuilder.build(incident)

        evidence = []

        for item in items:

            record = Evidence(

                incident_id=incident.id,

                evidence_type=item["type"],

                value=item["value"],

                risk=item["risk"],

                source="Correlation Engine",

            )

            db.add(record)

            evidence.append(record)

        db.flush()

        return evidence

    @staticmethod
    def get_by_incident(
        db: Session,
        incident_id: int,
    ):

        return (

            db.query(Evidence)

            .filter(

                Evidence.incident_id == incident_id

            )

            .all()

        )