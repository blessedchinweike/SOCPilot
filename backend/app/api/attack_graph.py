from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.services.incident_service import IncidentService
from app.services.attack_graph_service import AttackGraphService

router = APIRouter(
    prefix="/attack-graph",
    tags=["Attack Graph"],
)


@router.get("/{incident_id}")
def graph(
    incident_id: int,
    db: Session = Depends(get_db),
):

    incident = IncidentService.get_one(
        db,
        incident_id,
    )

    return AttackGraphService.generate(
        incident
    )