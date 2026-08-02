from sqlalchemy import (
    Column,
    Integer,
    Text,
    Float,
    DateTime,
    ForeignKey,
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.database import Base


class Investigation(Base):

    __tablename__ = "investigations"

    id = Column(Integer, primary_key=True)

    incident_id = Column(
        Integer,
        ForeignKey("incidents.id"),
        unique=True,
        nullable=False,
    )

    # ==========================
    # AI Report
    # ==========================

    executive_summary = Column(Text)

    technical_analysis = Column(Text)

    attack_story = Column(Text)

    mitre_mapping = Column(Text)

    iocs = Column(Text)

    business_impact = Column(Text)

    containment_actions = Column(Text)

    eradication_steps = Column(Text)

    recovery_plan = Column(Text)

    lessons_learned = Column(Text)

    # ==========================
    # AI Scores
    # ==========================

    risk = Column(Text)

    confidence = Column(Float)

    # ==========================
    # Workflow
    # ==========================

    status = Column(
        Text,
        default="Open",
    )

    assigned_to = Column(Text)

    # ==========================
    # Metadata
    # ==========================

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
        back_populates="investigation",
    )
    timeline = relationship(
    "TimelineEvent",
    back_populates="investigation",
    cascade="all, delete-orphan",
)
    notes = relationship(
    "IncidentNote",
    back_populates="investigation",
    cascade="all, delete-orphan",
)
    embedding = relationship(
    "InvestigationEmbedding",
    uselist=False,
    back_populates="investigation",
)