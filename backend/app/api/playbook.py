from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db

from app.services.incident_service import IncidentService
from app.ai.playbook_engine import PlaybookEngine
from app.ai.response_engine import ResponseEngine

router = APIRouter(
    prefix="/playbook",
    tags=["Playbook"],
)


@router.get("/{incident_id}")
def get_playbook(
    incident_id: int,
    db: Session = Depends(get_db),
):

    incident = IncidentService.get_one(
        db,
        incident_id,
    )

    if incident is None:

        raise HTTPException(
            status_code=404,
            detail="Incident not found",
        )

    return PlaybookEngine.get_playbook(
        incident.mitre_technique
    )


@router.post("/execute/{incident_id}")
def execute_playbook(
    incident_id: int,
    db: Session = Depends(get_db),
):

    incident = IncidentService.get_one(
        db,
        incident_id,
    )

    if incident is None:

        raise HTTPException(
            status_code=404,
            detail="Incident not found",
        )

    playbook = PlaybookEngine.get_playbook(
        incident.mitre_technique
    )

    results = ResponseEngine.execute(
        playbook,
        incident,
    )

    return {
        "playbook": playbook,
        "results": results,
    }