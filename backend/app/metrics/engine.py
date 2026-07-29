from sqlalchemy import func

from app.models.alert import Alert
from app.models.incident import Incident
from app.models.campaign import Campaign
from app.models.response_log import ResponseLog
from app.models.investigation import Investigation
from app.metrics.trend import TrendEngine
from app.metrics.mitre import MITREMetrics
from app.metrics.source import SourceMetrics
from app.metrics.time import TimeMetrics
from app.models.incident import Incident

class MetricsEngine:

    @staticmethod
    def summary(db):

        total_alerts = db.query(
            Alert
        ).count()

        total_incidents = db.query(
            Incident
        ).count()

        total_campaigns = db.query(
            Campaign
        ).count()

        total_responses = db.query(
            ResponseLog
        ).count()

        avg_confidence = (
            db.query(
                func.avg(
                    Investigation.confidence
                )
            )
            .scalar()
            or 0
        )

        critical = (
            db.query(Incident)
            .filter(
                Incident.severity == "Critical"
            )
            .count()
        )

        high = (
            db.query(Incident)
            .filter(
                Incident.severity == "High"
            )
            .count()
        )

        medium = (
            db.query(Incident)
            .filter(
                Incident.severity == "Medium"
            )
            .count()
        )

        low = (
            db.query(Incident)
            .filter(
                Incident.severity == "Low"
            )
            .count()
        )

        return {

    "summary": {

        "alerts": total_alerts,

        "incidents": total_incidents,

        "campaigns": total_campaigns,

        "responses": total_responses,

        "average_confidence": round(
            avg_confidence,
            2,
        ),

        "severity": {

            "critical": critical,

            "high": high,

            "medium": medium,

            "low": low,

        },

    },

    "incident_trend": TrendEngine.incidents(
        db,
    ),

    "top_sources": SourceMetrics.top(
        db,
    ),

    "top_mitre": MITREMetrics.top(
        db,
    ),

    "mttd": TimeMetrics.mttd(
        db,
    ),

    "mttr": TimeMetrics.mttr(
        db,
    ),

}