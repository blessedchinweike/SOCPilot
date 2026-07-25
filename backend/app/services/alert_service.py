from sqlalchemy.orm import Session

from app.models.alert import Alert
from app.websocket.manager import manager

class AlertService:

    @staticmethod
    def create_alert(
        db: Session,
        alert: Alert
    ):
        """
        Creates an alert.

        Future responsibilities:

        • Save alert
        • Correlate incidents
        • Broadcast WebSocket
        • Trigger AI Investigation
        • Trigger Threat Intelligence

        """

        db.add(alert)

        db.commit()

        db.refresh(alert)

        return alert