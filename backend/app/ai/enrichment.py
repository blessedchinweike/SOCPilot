from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    DateTime,
    Text,
)

from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.database import Base


class Enrichment(Base):

    __tablename__ = "enrichments"

    id = Column(
        Integer,
        primary_key=True,
    )

    incident_id = Column(
        Integer,
        ForeignKey("incidents.id"),
        nullable=False,
    )

    indicator = Column(
        String(255),
        nullable=False,
    )

    indicator_type = Column(
        String(50),
        nullable=False,
    )

    provider = Column(
        String(100),
        nullable=False,
    )

    risk = Column(
        String(50),
        default="Unknown",
    )

    confidence = Column(
        Integer,
        default=0,
    )

    summary = Column(
        Text,
    )

    raw_response = Column(
        Text,
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    incident = relationship(
        "Incident",
        back_populates="enrichments",
    )