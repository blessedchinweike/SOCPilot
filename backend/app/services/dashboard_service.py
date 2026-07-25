from collections import Counter
from sqlalchemy.orm import Session

from app.models.alert import Alert


def get_dashboard_stats(db: Session):
    alerts = db.query(Alert).all()

    total_alerts = len(alerts)

    critical = len([a for a in alerts if a.rule_level >= 12])

    high = len([a for a in alerts if 8 <= a.rule_level < 12])

    return {
        "total_alerts": total_alerts,
        "critical_alerts": critical,
        "high_alerts": high,
    }


def get_top_source_ips(db: Session, limit: int = 5):
    alerts = db.query(Alert).all()

    ips = [alert.source_ip for alert in alerts if alert.source_ip]

    counts = Counter(ips)

    return [
        {
            "ip": ip,
            "alerts": count,
        }
        for ip, count in counts.most_common(limit)
    ]


def get_mitre_statistics(db: Session):
    alerts = db.query(Alert).all()

    techniques = [
        alert.mitre_technique
        for alert in alerts
        if alert.mitre_technique
    ]

    counts = Counter(techniques)

    return [
        {
            "technique": technique,
            "count": count,
        }
        for technique, count in counts.most_common()
    ]


def get_severity_breakdown(db: Session):
    alerts = db.query(Alert).all()

    return {
        "critical": len([a for a in alerts if a.rule_level >= 12]),
        "high": len([a for a in alerts if 8 <= a.rule_level < 12]),
        "medium": len([a for a in alerts if 5 <= a.rule_level < 8]),
        "low": len([a for a in alerts if a.rule_level < 5]),
    }