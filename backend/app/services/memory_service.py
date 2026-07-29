from sqlalchemy.orm import Session

from app.models.incident_memory import IncidentMemory


class MemoryService:

    @staticmethod
    def remember(
        db: Session,
        incident,
    ):

        memory = IncidentMemory(
            incident_id=incident.id,
            source_ip=incident.source_ip,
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
        )

        db.add(memory)
        db.commit()

        return memory

    @staticmethod
    def history(
        db: Session,
        source_ip: str,
    ):

        return (
            db.query(IncidentMemory)
            .filter(
                IncidentMemory.source_ip == source_ip
            )
            .all()
        )