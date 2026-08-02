from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey,
)
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.db.database import Base


class IncidentNote(Base):
    __tablename__ = "incident_notes"

    id = Column(Integer, primary_key=True)

    incident_id = Column(
        Integer,
        ForeignKey("incidents.id"),
    )
    investigation_id = Column(
        Integer,
        ForeignKey("investigations.id"),
)

    investigation = relationship(
        "Investigation",
        back_populates="notes",
)
    author = Column(
        String,
        default="Analyst",
    )

    note = Column(Text)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    incident = relationship(
        "Incident",
        back_populates="notes",
    )