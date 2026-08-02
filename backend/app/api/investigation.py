from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import json

from app.db.database import get_db

from app.models.incident_analysis import IncidentAnalysis

from app.services.incident_service import IncidentService

router = APIRouter(
    prefix="/investigation",
    tags=["AI Investigation"],
)


@router.get("/{incident_id}")
def get_investigation(
    incident_id: int,
    db: Session = Depends(get_db),
):

    incident = IncidentService.get(
        db,
        incident_id,
    )

    if incident is None:
        raise HTTPException(
            status_code=404,
            detail="Incident not found",
        )

    analysis = (
        db.query(IncidentAnalysis)
        .filter(
            IncidentAnalysis.incident_id == incident_id
        )
        .first()
    )

    if analysis is None:
        raise HTTPException(
            status_code=404,
            detail="Analysis not found",
        )

    return {

        "incident": {

            "id": incident.id,

            "title": incident.title,

            "description": incident.description,

            "severity": incident.severity,

            "confidence": incident.confidence,

            "source_ip": incident.source_ip,

            "destination_ip": incident.destination_ip,

            "mitre_technique": incident.mitre_technique,

            "mitre_name": incident.mitre_name,

            "mitre_tactic": incident.mitre_tactic,

        },

        "executive_summary": analysis.executive_summary,

        "technical_summary": analysis.technical_summary,

        "root_cause": analysis.root_cause,

        "attack_story": analysis.attack_story,

        "attack_chain": json.loads(
            analysis.attack_chain or "[]"
        ),

        "mitre_analysis": json.loads(
            analysis.mitre_analysis or "[]"
        ),

        "ioc_summary": json.loads(
            analysis.ioc_summary or "[]"
        ),

        "affected_assets": json.loads(
            analysis.affected_assets or "[]"
        ),

        "business_impact": analysis.business_impact,

        "severity": analysis.severity,

        "confidence": analysis.confidence,

        "recommendations": json.loads(
            analysis.recommendations or "[]"
        ),

        "containment": json.loads(
            analysis.containment or "[]"
        ),

        "eradication": json.loads(
            analysis.eradication or "[]"
        ),

        "recovery": json.loads(
            analysis.recovery or "[]"
        ),

        "lessons_learned": analysis.lessons_learned,

    }