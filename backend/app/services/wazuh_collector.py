from sqlalchemy.orm import Session

from app.models.alert import Alert

from app.services.wazuh_service import WazuhService

from app.services.wazuh_normalizer import WazuhNormalizer


class WazuhCollector:

    def __init__(self):

        self.service = WazuhService()

    def collect(self, db: Session):

        alerts = self.service.latest_alerts(100)

        inserted = 0

        for alert in alerts:

            normalized = WazuhNormalizer.normalize(
                alert
            )

            exists = db.query(
                Alert
            ).filter_by(
                wazuh_id=normalized["wazuh_id"]
            ).first()

            if exists:
                continue

            db.add(
                Alert(**normalized)
            )

            inserted += 1

        db.commit()

        return inserted