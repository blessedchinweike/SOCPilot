from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db

from app.models.alert import Alert

from app.correlation.engine import correlate

from app.ai.investigation_ai import InvestigationAI

router = APIRouter(
    prefix="/investigation",
    tags=["AI Investigation"],
)


@router.get("/")
def investigate_all(
    db: Session = Depends(get_db),
):

    alerts = db.query(Alert).all()

    incidents = correlate(alerts)

    investigations = []

    for incident in incidents:

        ai = InvestigationAI.investigate(
            incident
        )

        investigations.append(
            {
                "incident": incident.model_dump(),

                "risk": ai.get("risk", "Unknown"),

                "confidence": ai.get(
                    "confidence",
                    incident.confidence,
                ),

                "summary": ai.get(
                    "summary",
                    "",
                ),

                "impact": ai.get(
                    "impact",
                    "",
                ),

                "recommendations": ai.get(
                    "recommendations",
                    [],
                ),
            }
        )

    return investigations


@router.get("/{incident_id}")
def investigate_one(
    incident_id: int,
    db: Session = Depends(get_db),
):

    alerts = db.query(Alert).all()

    incidents = correlate(alerts)

    incident = next(
        (
            i
            for i in incidents
            if i.incident_id == incident_id
        ),
        None,
    )

    if incident is None:

        raise HTTPException(
            status_code=404,
            detail="Incident not found",
        )

    ai = InvestigationAI.investigate(
        incident
    )

    return {

        "incident": incident.model_dump(),

        "risk": ai.get(
            "risk",
            "Unknown",
        ),

        "confidence": ai.get(
            "confidence",
            incident.confidence,
        ),

        "summary": ai.get(
            "summary",
            "",
        ),

        "impact": ai.get(
            "impact",
            "",
        ),

        "recommendations": ai.get(
            "recommendations",
            [],
        ),
    }