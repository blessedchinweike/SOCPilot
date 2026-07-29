from sqlalchemy.orm import Session

from app.models.incident import Incident
from app.models.alert import Alert
from app.correlation.engine import correlate

from app.services.memory_service import MemoryService
from app.services.campaign_service import CampaignService


class IncidentService:

    @staticmethod
    def process(db: Session):

        alerts = (
            db.query(Alert)
            .all()
        )

        print(f"[Collector] Alerts: {len(alerts)}")

        if alerts:
            print(alerts[0].__dict__)

        correlated = correlate(alerts)

        print(
            f"[Correlation] Incidents: {len(correlated)}"
        )

        persisted = []

        for item in correlated:

            existing = (
                db.query(Incident)
                .filter(
                    Incident.title == item.title,
                    Incident.source_ip == item.source_ip,
                    Incident.status == "Open",
                )
                .first()
            )

            if existing:

                persisted.append(existing)

                continue

            incident = Incident(

                title=item.title,

                description=item.description,

                severity=item.severity,

                confidence=item.confidence,

                status=item.status,

                source_ip=item.source_ip,

                destination_ip=item.destination_ip,

                mitre_technique=item.mitre_technique,

                mitre_name=item.mitre_name,

                mitre_tactic=item.mitre_tactic,

                alert_count=item.alerts,

                first_seen=item.first_seen,

                last_seen=item.last_seen,

            )

            db.add(incident)

            db.flush()

            campaign = CampaignService.detect(
                db,
                incident,
            )

            if campaign:

                CampaignService.update(
                    db,
                    campaign,
                    incident,
                )

            else:

                campaign = CampaignService.create(
                    db,
                    incident,
                )

            incident.campaign_id = campaign.id

            MemoryService.remember(
                db,
                incident,
            )

            persisted.append(incident)

            print(
                f"[Incident] Created: {incident.title}"
            )

        db.commit()

        for incident in persisted:
            db.refresh(incident)

        return persisted

    @staticmethod
    def get_all(db: Session):

        return (
            db.query(Incident)
            .order_by(
                Incident.created_at.desc()
            )
            .all()
        )

    @staticmethod
    def get_one(
        db: Session,
        incident_id: int,
    ):

        return (
            db.query(Incident)
            .filter(
                Incident.id == incident_id,
            )
            .first()
        )