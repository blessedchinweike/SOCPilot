from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.incident import Incident

router = APIRouter(
    prefix="/attack-graph",
    tags=["Attack Graph"],
)


@router.get("/")
def attack_graph(
    db: Session = Depends(get_db),
):

    incidents = db.query(Incident).all()

    nodes = []

    edges = []

    for incident in incidents:

        nodes.append({

            "id": str(incident.id),

            "label": incident.title,

            "severity": incident.severity,

            "technique": incident.mitre_technique,

        })

    for i in range(len(nodes) - 1):

        edges.append({

            "source": nodes[i]["id"],

            "target": nodes[i + 1]["id"],

        })

    return {

        "nodes": nodes,

        "edges": edges,

    }