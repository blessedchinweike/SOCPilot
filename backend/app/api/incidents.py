from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.alert import Alert
from app.correlation.engine import correlate

router = APIRouter(
    prefix="/incidents",
    tags=["Incidents"],
)


@router.get("/")
def get_incidents(db: Session = Depends(get_db)):
    alerts = db.query(Alert).all()
    return correlate(alerts)


@router.get("/{incident_id}")
def get_incident(
    incident_id: int,
    db: Session = Depends(get_db)
):
    alerts = db.query(Alert).all()

    incidents = correlate(alerts)

    for incident in incidents:
        if incident["incident_id"] == incident_id:
            return incident

    raise HTTPException(
        status_code=404,
        detail="Incident not found",
    )