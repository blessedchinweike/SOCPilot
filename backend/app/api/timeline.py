from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.db.database import get_db

from app.models.alert import Alert

from app.correlation.engine import correlate
from app.timeline.builder import TimelineBuilder

router = APIRouter(
    prefix="/timeline",
    tags=["Timeline"],
)


@router.get("/{incident_id}")
def get_timeline(
    incident_id: int,
    db: Session = Depends(get_db),
):

    alerts = db.query(Alert).all()

    incidents = correlate(alerts)

    incident = None

    for i in incidents:

        if i.incident_id == incident_id:
            incident = i
            break

    if incident is None:

        raise HTTPException(
            status_code=404,
            detail="Incident not found",
        )

    timeline = TimelineBuilder.build(
        incident
    )

    return timeline