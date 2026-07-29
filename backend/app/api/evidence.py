from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.services.incident_service import IncidentService
from app.services.evidence_service import EvidenceService

router = APIRouter(
    prefix="/evidence",
    tags=["Evidence"],
)


@router.get("/{incident_id}")
def get_evidence(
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

    return EvidenceService.collect(
        incident
    )