from sqlalchemy.orm import Session

from app.models.alert import Alert
from app.models.incident import Incident

from app.correlation.engine import correlate

from app.services.investigation_service import InvestigationService
from app.services.campaign_service import CampaignService
from app.services.timeline import TimelineService
from app.services.evidence_service import EvidenceService
from app.services.analysis_service import AnalysisService
from app.services.memory_service import MemoryService
from app.services.enrichment_service import EnrichmentService

from app.ai.risk import RiskEngine
from app.ai.recommendation_ai import RecommendationAI
from app.schemas import incident


class IncidentService:

    @staticmethod
    def process(db: Session):

        alerts = db.query(Alert).all()

        print(f"[Collector] Loaded {len(alerts)} alerts")

        incidents = correlate(alerts)

        print(f"[Correlation] Produced {len(incidents)} incidents")

        processed = []

        for item in incidents:

            incident = IncidentService._find_existing(
                db,
                item,
            )

            if incident:

                incident.alert_count += item.alerts

                incident.last_seen = item.last_seen

                incident.confidence = max(
                    incident.confidence,
                    item.confidence,
        )

                db.flush()

                processed.append(incident)

                continue

            incident = IncidentService._create_incident(
                db,
                item,
            )

            processed.append(incident)

        db.commit()

        for incident in processed:
            db.refresh(incident)

        return processed

    @staticmethod
    def _find_existing(
        db: Session,
        item,
    ):

        return None

    @staticmethod
    def _create_incident(
        db: Session,
        item,
    ):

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

        print(f"[Incident] Created -> {incident.title}")

        IncidentService._enrich(
            db,
            incident,
        )

        return incident

    @staticmethod
    def _enrich(
        db: Session,
        incident: Incident,
    ):

        # ---------------------------------
        # Collect Evidence
        # ---------------------------------

        evidence = EvidenceService.collect(
            db=db,
            incident=incident,
        )

        # ---------------------------------
        # Threat Intelligence
        # ---------------------------------

        EnrichmentService.enrich(
            db=db,
            incident=incident,
        )

        # ---------------------------------
        # Risk Scoring
        # ---------------------------------

        risk = RiskEngine.calculate(
            incident,
            evidence,
        )

        incident.severity = risk["level"]
        incident.confidence = risk["score"]

        # ---------------------------------
        # Campaign Correlation
        # ---------------------------------

        campaign = CampaignService.detect(
            db=db,
            incident=incident,
        )

        if campaign is None:

            campaign = CampaignService.create(
                db=db,
                incident=incident,
            )

            created = True

        else:

            CampaignService.update(
                db=db,
                campaign=campaign,
                incident=incident,
            )

            created = False

        incident.campaign = campaign

        # ---------------------------------
        # AI Investigation
        # ---------------------------------

        analysis = AnalysisService.analyze(
            db=db,
            incident=incident,
        )

        # ---------------------------------
        # Store Memory + Embedding
        # ---------------------------------

        MemoryService.save(
            db=db,
            incident=incident,
            analysis={
                "executive_summary": analysis.executive_summary,
                "confidence": analysis.confidence,
            },
        )

        # ---------------------------------
        # Retrieve Similar Incidents
        # ---------------------------------

        similar = MemoryService.find_similar(
            db=db,
            incident=incident,
        )

        print(
            f"[Memory] Found {len(similar)} similar incidents."
        )

        # ---------------------------------
        # Investigation
        # ---------------------------------

        investigation = InvestigationService.create(
            db=db,
            incident=incident,
        )

        # ---------------------------------
        # AI Recommendations
        # ---------------------------------

        recommendations = (
            RecommendationAI.generate(
                incident,
            )
            or []
        )

        incident.recommendations = "\n".join(
            recommendations
        )

        # ---------------------------------
        # Timeline
        # ---------------------------------

        TimelineService.add_event(
            db=db,
            investigation=investigation,
            event_type="INVESTIGATION_CREATED",
            description="Investigation automatically created.",
        )

        TimelineService.add_event(
            db=db,
            investigation=investigation,
            event_type=(
                "CAMPAIGN_CREATED"
                if created
                else "CAMPAIGN_ASSIGNED"
            ),
            description=(
                f"Campaign '{campaign.name}' created."
                if created
                else f"Assigned to campaign '{campaign.name}'."
            ),
        )

        TimelineService.add_event(
            db=db,
            investigation=investigation,
            event_type="RISK_ANALYZED",
            description=f"Risk Score: {risk['score']} ({risk['level']})",
        )

        TimelineService.add_event(
            db=db,
            investigation=investigation,
            event_type="EVIDENCE_COLLECTED",
            description=f"{len(evidence)} evidence item(s) collected.",
        )

        TimelineService.add_event(
            db=db,
            investigation=investigation,
            event_type="MEMORY_STORED",
            description="Incident embedded into AI memory.",
        )

    @staticmethod
    def get_all(
        db: Session,
    ):

        return (
            db.query(Incident)
            .order_by(
                Incident.created_at.desc()
            )
            .all()
        )

    @staticmethod
    def get(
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