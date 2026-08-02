from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Text,
    ForeignKey,
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.database import Base


class Incident(Base):

    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)

    # -------------------------
    # Basic Information
    # -------------------------

    title = Column(String(255), nullable=False)

    description = Column(Text)

    severity = Column(String(50), nullable=False)

    confidence = Column(Integer, default=50)

    status = Column(String(50), default="Open")

    # -------------------------
    # Network
    # -------------------------

    source_ip = Column(String(100))

    destination_ip = Column(String(100))

    # -------------------------
    # MITRE ATT&CK
    # -------------------------

    mitre_technique = Column(String(100))

    mitre_name = Column(String(255))

    mitre_tactic = Column(String(255))

    # -------------------------
    # Statistics
    # -------------------------

    alert_count = Column(Integer, default=0)

    # -------------------------
    # Timeline
    # -------------------------

    first_seen = Column(DateTime(timezone=True))

    last_seen = Column(DateTime(timezone=True))

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )

    # -------------------------
    # Campaign Relationship
    # -------------------------

    campaign_id = Column(
        Integer,
        ForeignKey("campaigns.id"),
        nullable=True,
    )

    campaign = relationship(
        "Campaign",
        back_populates="incidents",
    )

    # -------------------------
    # Alert Relationship
    # -------------------------

    alerts = relationship(
        "Alert",
        back_populates="incident",
        cascade="all, delete-orphan",
    )

    # -------------------------
    # Investigation
    # -------------------------

    investigation = relationship(
        "Investigation",
        back_populates="incident",
        uselist=False,
        cascade="all, delete-orphan",
    )

    # -------------------------
    # Timeline Events
    # -------------------------

    timeline = relationship(
        "TimelineEvent",
        back_populates="incident",
        cascade="all, delete-orphan",
    )

    # -------------------------
    # Notes
    # -------------------------

    notes = relationship(
        "IncidentNote",
        back_populates="incident",
        cascade="all, delete-orphan",
    )

    evidence = relationship(
        "Evidence",
        back_populates="incident",
        cascade="all, delete-orphan",
    )

    enrichments = relationship(
        "Enrichment",
        back_populates="incident",
        cascade="all, delete-orphan",
    )

    analysis = relationship(
    "IncidentAnalysis",
    back_populates="incident",
    uselist=False,
    cascade="all, delete-orphan",
    )

    timeline = relationship(
    "TimelineEvent",
    back_populates="incident",
    cascade="all, delete-orphan",
    )