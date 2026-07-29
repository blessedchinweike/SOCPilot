from sqlalchemy.orm import Session

from app.models.alert import Alert


class CampaignService:

    @staticmethod
    def detect(db: Session, source_ip: str):

        alerts = (
            db.query(Alert)
            .filter(Alert.source_ip == source_ip)
            .all()
        )

        return {
            "count": len(alerts),
            "campaign": len(alerts) >= 5,
        }