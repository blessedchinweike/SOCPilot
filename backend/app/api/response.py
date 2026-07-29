from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.database import get_db

from app.services.incident_service import IncidentService
from app.services.response_service import ResponseService

router = APIRouter(
    prefix="/response",
    tags=["SOAR"],
)


@router.get("/{incident_id}")
def recommend(
    incident_id: int,
    db: Session = Depends(get_db),
):

    incident = IncidentService.get_one(
        db,
        incident_id,
    )

    return ResponseService.generate(
        incident,
    )


@router.post("/{incident_id}/execute")
def execute(
    incident_id: int,
    db: Session = Depends(get_db),
):

    incident = IncidentService.get_one(
        db,
        incident_id,
    )

    return ResponseService.execute(
        db,
        incident,
    )