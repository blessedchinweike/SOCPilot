from sqlalchemy.orm import Session

from app.models.timeline import TimelineEvent
from app.models.investigation import Investigation


class TimelineService:

    @staticmethod
    def add_event(
        db: Session,
        investigation: Investigation,
        event_type: str,
        description: str,
    ):

        event = TimelineEvent(

            investigation_id=investigation.id,

            incident_id=investigation.incident_id,

            event_type=event_type,

            description=description,

        )

        db.add(event)

        db.flush()

        return event

    @staticmethod
    def get_events(
        db: Session,
        investigation_id: int,
    ):

        return (
            db.query(TimelineEvent)
            .filter(
                TimelineEvent.investigation_id == investigation_id
            )
            .order_by(
                TimelineEvent.created_at.asc()
            )
            .all()
        )