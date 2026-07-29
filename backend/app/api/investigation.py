from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.investigation import Investigation
from app.services.incident_service import IncidentService
from app.services.investigation_service import InvestigationService

router = APIRouter(
    prefix="/investigation",
    tags=["AI Investigation"],
)


@router.get("/")
def investigate_all(
    db: Session = Depends(get_db),
):

    incidents = IncidentService.get_all(db)

    results = []

    for incident in incidents:

        investigation = InvestigationService.investigate(
            db,
            incident,
        )

        results.append(
            {
                "incident": incident.model_dump(),
                "risk": investigation.risk,
                "confidence": investigation.confidence,
                "summary": investigation.summary,
                "impact": investigation.impact,
                "recommendations": (
                    investigation.recommendations.split("\n")
                    if investigation.recommendations
                    else []
                ),
            }
        )

    return results


@router.get("/{incident_id}")
def get_investigation(
    incident_id: int,
    db: Session = Depends(get_db),
):

    investigation = (
        db.query(Investigation)
        .filter(
            Investigation.incident_id == incident_id
        )
        .first()
    )

    if not investigation:
        raise HTTPException(
            status_code=404,
            detail="Investigation not found",
        )

    incident = IncidentService.get_one(
        db,
        incident_id,
    )

    if not incident:
        raise HTTPException(
            status_code=404,
            detail="Incident not found",
        )

    return {
        "incident": incident.model_dump(),
        "risk": investigation.risk,
        "confidence": investigation.confidence,
        "summary": investigation.summary,
        "impact": investigation.impact,
        "recommendations": (
            investigation.recommendations.split("\n")
            if investigation.recommendations
            else []
        ),
    }