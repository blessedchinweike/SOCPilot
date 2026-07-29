from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.db.database import get_db

from app.reports.report_service import (
    ReportService,
)

router = APIRouter(
    prefix="/reports",
    tags=["Reports"],
)


@router.get("/{incident_id}")

def generate_report(
    incident_id: int,
    db: Session = Depends(get_db),
):

    file = ReportService.generate(
        db,
        incident_id,
    )

    return {

        "report": file,

    }