from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.db.database import get_db

from app.services.autonomous_investigation import (
    AutonomousInvestigation,
)

router = APIRouter(
    prefix="/autonomous",
    tags=["Autonomous Investigation"],
)


@router.get("/{incident_id}")
def investigate(
    incident_id: int,
    db: Session = Depends(get_db),
):

    report = AutonomousInvestigation.investigate(
        db,
        incident_id,
    )

    if report is None:

        raise HTTPException(
            status_code=404,
            detail="Incident not found",
        )

    return report