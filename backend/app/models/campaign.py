from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    DateTime,
    Text,
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.database import Base


class Campaign(Base):
    __tablename__ = "campaigns"

    id = Column(Integer, primary_key=True, index=True)

    # Campaign Information
    name = Column(String(200), nullable=False)

    summary = Column(Text)

    attack_type = Column(String(100))

    risk = Column(String(50), default="Low")

    confidence = Column(Float, default=0)

    status = Column(String(50), default="Active")

    # MITRE
    mitre_tactic = Column(String(150))

    # Infrastructure
    source_ip = Column(String(100))

    # Statistics
    incident_count = Column(Integer, default=0)

    # Timeline
    first_seen = Column(DateTime(timezone=True))

    last_seen = Column(DateTime(timezone=True))

    recommendations = Column(Text)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )

    # Relationships
    incidents = relationship(
        "Incident",
        back_populates="campaign",
        cascade="all",
    )