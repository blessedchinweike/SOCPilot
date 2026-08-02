from sqlalchemy import (
    Column,
    Integer,
    Text,
    Float,
    DateTime,
    ForeignKey,
)

from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.db.database import Base


class IncidentAnalysis(Base):

    __tablename__ = "incident_analysis"

    id = Column(Integer, primary_key=True)

    incident_id = Column(
        Integer,
        ForeignKey("incidents.id"),
        unique=True,
        nullable=False,
    )

    executive_summary = Column(Text)

    technical_summary = Column(Text)

    root_cause = Column(Text)

    attack_story = Column(Text)

    attack_chain = Column(Text)

    mitre_analysis = Column(Text)

    ioc_summary = Column(Text)

    affected_assets = Column(Text)

    business_impact = Column(Text)

    severity = Column(Text)

    confidence = Column(Float)

    recommendations = Column(Text)

    containment = Column(Text)

    eradication = Column(Text)

    recovery = Column(Text)

    lessons_learned = Column(Text)

    model = Column(Text)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )

    incident = relationship(
        "Incident",
        back_populates="analysis",
    )