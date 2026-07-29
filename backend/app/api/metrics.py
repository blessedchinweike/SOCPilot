from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.database import get_db

from app.metrics.engine import MetricsEngine

router = APIRouter(
    prefix="/metrics",
    tags=["Metrics"],
)


@router.get("/")
def metrics(
    db: Session = Depends(get_db),
):

    return MetricsEngine.summary(
        db,
    )