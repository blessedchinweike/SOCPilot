from sqlalchemy.orm import Session

from app.models.alert import Alert
from app.schemas.normalized_event import NormalizedEvent


def get_all_events(db: Session):
    return (
        db.query(Alert)
        .order_by(Alert.created_at.desc())
        .all()
    )


def save_event(db: Session, event: NormalizedEvent) -> Alert:
    alert = Alert(
        source=event.source,
        timestamp=event.timestamp,
        agent_name=event.agent_name,
        rule_id=event.rule_id,
        rule_level=event.rule_level,
        description=event.description,
        source_ip=event.source_ip,
        mitre_technique=event.mitre_technique,
        raw_json=event.raw_event,
    )

    db.add(alert)
    db.commit()
    db.refresh(alert)

    return alert