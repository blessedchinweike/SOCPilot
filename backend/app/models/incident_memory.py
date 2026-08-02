from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Text,
    DateTime,
    ForeignKey,
)

from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.database import Base


class IncidentMemory(Base):

    __tablename__ = "incident_memory"

    id = Column(Integer, primary_key=True, index=True)

    incident_id = Column(
        Integer,
        ForeignKey("incidents.id"),
        nullable=False,
    )

    summary = Column(Text, nullable=False)

    source_ip = Column(String(45))

    destination_ip = Column(String(45))

    username = Column(String(100))

    hostname = Column(String(100))

    mitre_technique = Column(String(100))

    severity = Column(String(30))

    confidence = Column(Float)

    # JSON string for now.
    # Later we'll migrate this to pgvector Vector(768)
    embedding = Column(Text)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    incident = relationship("Incident")