from sqlalchemy import *
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.database import Base


class Campaign(Base):

    __tablename__ = "campaigns"

    id = Column(Integer, primary_key=True)

    name = Column(String(200))

    source_ip = Column(String(100))

    mitre_tactic = Column(String(150))

    confidence = Column(Float)

    first_seen = Column(DateTime(timezone=True))

    last_seen = Column(DateTime(timezone=True))

    incident_count = Column(Integer, default=1)

    attack_type = Column(String(100))

    recommendations = Column(Text)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    incidents = relationship(
        "Incident",
        back_populates="campaign",
        cascade="all",
    )