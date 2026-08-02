import json

from sqlalchemy import text
from sqlalchemy.orm import Session

from app.ai.ollama import Ollama
from app.models.incident_memory import IncidentMemory


class MemoryService:

    @staticmethod
    def remember(
        db: Session,
        incident,
    ):

        summary = f"""
Title: {incident.title}

Description:
{incident.description}

Severity:
{incident.severity}

MITRE:
{incident.mitre_technique}
"""

        embedding = Ollama.embed(summary)

        memory = IncidentMemory(

            incident_id=incident.id,

            summary=summary,

            source_ip=incident.source_ip,

            destination_ip=incident.destination_ip,

            username=getattr(
                incident,
                "username",
                None,
            ),

            hostname=getattr(
                incident,
                "hostname",
                None,
            ),

            mitre_technique=incident.mitre_technique,

            severity=incident.severity,

            confidence=incident.confidence,

            embedding=json.dumps(embedding),

        )

        db.add(memory)

        db.commit()

        db.refresh(memory)

        return memory

    @staticmethod
    def find_similar(
        db: Session,
        incident,
        limit: int = 5,
    ):

        summary = f"""
Title: {incident.title}

Description:
{incident.description}

Severity:
{incident.severity}

MITRE:
{incident.mitre_technique}
"""

        embedding = Ollama.embed(summary)

        try:

            sql = text(
                """
                SELECT *

                FROM incident_memory

                ORDER BY embedding <=> CAST(:embedding AS vector)

                LIMIT :limit
                """
            )

            rows = db.execute(
                sql,
                {
                    "embedding": str(embedding),
                    "limit": limit,
                },
            )

            return rows.fetchall()

        except Exception:

            # pgvector unavailable.
            # Fall back to latest memories.

            return (

                db.query(IncidentMemory)

                .order_by(
                    IncidentMemory.created_at.desc()
                )

                .limit(limit)

                .all()

            )

    @staticmethod
    def get_by_incident(
        db: Session,
        incident_id: int,
    ):

        return (

            db.query(IncidentMemory)

            .filter(
                IncidentMemory.incident_id == incident_id
            )

            .all()

        )