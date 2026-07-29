from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.incident import Incident
from app.models.investigation import Investigation
from app.models.campaign import Campaign
from app.models.response_log import ResponseLog

from app.reports.report_generator import ReportGenerator


class ReportService:

    @staticmethod
    def generate(
        db: Session,
        incident_id: int,
    ):

        incident = (
            db.query(Incident)
            .filter(
                Incident.id == incident_id
            )
            .first()
        )

        if incident is None:
            raise HTTPException(
                status_code=404,
                detail=f"Incident {incident_id} not found",
            )

        investigation = (
            db.query(Investigation)
            .filter(
                Investigation.incident_id == incident.id
            )
            .first()
        )

        campaign = None

        if incident.campaign_id:

            campaign = (
                db.query(Campaign)
                .filter(
                    Campaign.id == incident.campaign_id
                )
                .first()
            )

        responses = (
            db.query(ResponseLog)
            .filter(
                ResponseLog.incident_id == incident.id
            )
            .all()
        )

        return ReportGenerator.generate(
            incident,
            investigation,
            campaign,
            responses,
        )