from sqlalchemy.orm import Session

from app.models.investigation import Investigation
from app.models.incident import Incident
from app.services.timeline import TimelineService


class InvestigationService:

    @staticmethod
    def create(
        db: Session,
        incident: Incident,
    ) -> Investigation:

        existing = (
            db.query(Investigation)
            .filter(
                Investigation.incident_id == incident.id
            )
            .first()
        )

        if existing:
            return existing

        investigation = Investigation(
            incident_id=incident.id,

            executive_summary=(
                f"Investigation opened for {incident.title}"
            ),

            technical_analysis="Pending AI analysis",

            attack_story="",

            mitre_mapping="",

            iocs="",

            business_impact="",

            containment_actions="",

            eradication_steps="",

            recovery_plan="",

            lessons_learned="",

            risk="Unknown",

            confidence=incident.confidence,

            status="Open",

            assigned_to=None,
        )

        db.add(investigation)
        db.flush()

        return investigation

    @staticmethod
    def get(
        db: Session,
        investigation_id: int,
    ) -> Investigation | None:

        return (
            db.query(Investigation)
            .filter(
                Investigation.id == investigation_id
            )
            .first()
        )

    @staticmethod
    def close(
        db: Session,
        investigation: Investigation,
    ) -> Investigation:

        investigation.status = "Closed"

        db.commit()
        db.refresh(investigation)

        return investigation

    @staticmethod
    def reopen(
        db: Session,
        investigation: Investigation,
    ) -> Investigation:

        investigation.status = "Open"

        db.commit()
        db.refresh(investigation)

        return investigation

    @staticmethod
    def update_report(
        db: Session,
        investigation: Investigation,
        executive_summary: str,
        technical_analysis: str,
        attack_story: str,
        mitre_mapping: str,
        iocs: str,
        business_impact: str,
        containment_actions: str,
        eradication_steps: str,
        recovery_plan: str,
        lessons_learned: str,
        risk: str,
        confidence: float,
    ) -> Investigation:

        investigation.executive_summary = executive_summary
        investigation.technical_analysis = technical_analysis
        investigation.attack_story = attack_story
        investigation.mitre_mapping = mitre_mapping
        investigation.iocs = iocs
        investigation.business_impact = business_impact
        investigation.containment_actions = containment_actions
        investigation.eradication_steps = eradication_steps
        investigation.recovery_plan = recovery_plan
        investigation.lessons_learned = lessons_learned
        investigation.risk = risk
        investigation.confidence = confidence

        TimelineService.add_event(
            db=db,
            investigation=investigation,
            event_type="INVESTIGATION_UPDATED",
            description="Investigation report updated."
        )

        db.commit()
        db.refresh(investigation)

        return investigation