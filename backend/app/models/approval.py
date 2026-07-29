from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey,
)
from sqlalchemy.sql import func

from app.db.database import Base


class Approval(Base):

    __tablename__ = "approvals"

    id = Column(Integer, primary_key=True)

    incident_id = Column(
        Integer,
        ForeignKey("incidents.id"),
    )

    action = Column(String)

    status = Column(
        String,
        default="Pending",
    )

    requested_by = Column(
        String,
        default="SOCPilot",
    )

    approved_by = Column(String)

    approved_at = Column(DateTime(timezone=True))

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )