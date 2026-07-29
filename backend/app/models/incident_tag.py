from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.db.database import Base


class IncidentTag(Base):
    __tablename__ = "incident_tags"

    id = Column(Integer, primary_key=True, index=True)

    incident_id = Column(
        Integer,
        ForeignKey("alerts.id"),
        nullable=False,
    )

    tag = Column(
        String,
        nullable=False,
    )

    incident = relationship("Alert")