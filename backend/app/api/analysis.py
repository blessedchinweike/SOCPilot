from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.incident_analysis import IncidentAnalysis

router = APIRouter(
    prefix="/analysis",
    tags=["Analysis"],
)


@router.get("/{incident_id}")
def get_analysis(
    incident_id: int,
    db: Session = Depends(get_db),
):

    analysis = (
        db.query(IncidentAnalysis)
        .filter(
            IncidentAnalysis.incident_id == incident_id
        )
        .first()
    )

    if not analysis:
        raise HTTPException(
            status_code=404,
            detail="Analysis not found",
        )

    return analysis