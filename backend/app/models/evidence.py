from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    DateTime,
    Text,
)
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.db.database import Base


class Evidence(Base):

    __tablename__ = "evidence"

    id = Column(Integer, primary_key=True)

    incident_id = Column(
        Integer,
        ForeignKey("incidents.id"),
        nullable=False,
    )

    evidence_type = Column(
        String(100),
        nullable=False,
    )

    value = Column(Text)

    source = Column(String(100))

    risk = Column(String(50))

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    incident = relationship(
        "Incident",
        back_populates="evidence",
    )
    