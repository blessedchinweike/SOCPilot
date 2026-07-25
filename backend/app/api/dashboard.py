from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.alert import Alert
from app.correlation.engine import correlate

from app.services.dashboard_service import (
    get_dashboard_stats,
    get_top_source_ips,
    get_mitre_statistics,
    get_severity_breakdown,
)

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"],
)


@router.get("/")
def dashboard(db: Session = Depends(get_db)):
    # Fetch all alerts
    alerts = db.query(Alert).all()

    # Generate incidents
    incidents = correlate(alerts)

    # Get dashboard statistics
    stats = get_dashboard_stats(db)

    # Add additional information
    stats["total_incidents"] = len(incidents)
    stats["top_source_ips"] = get_top_source_ips(db)
    stats["mitre"] = get_mitre_statistics(db)
    stats["severity"] = get_severity_breakdown(db)

    return stats