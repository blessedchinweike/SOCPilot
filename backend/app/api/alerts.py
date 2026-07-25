from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.alert import Alert
from app.schemas.alert import AlertCreate
from app.services.event_service import get_all_events


router = APIRouter(prefix="/alerts", tags=["Alerts"])


@router.get("/")
def list_alerts(db: Session = Depends(get_db)):
    return get_all_events(db)


@router.post("/")
def create_alert(alert: AlertCreate, db: Session = Depends(get_db)):
    db_alert = Alert(
        agent_name=alert.agent_name,
        rule_id=alert.rule_id,
        rule_level=alert.rule_level,
        description=alert.description,
        source_ip=alert.source_ip,
        destination_ip=alert.destination_ip,
        mitre_technique=alert.mitre_technique,
    )

    db.add(db_alert)
    db.commit()
    db.refresh(db_alert)

    return db_alert
