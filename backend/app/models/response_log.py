from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey,
)

from sqlalchemy.sql import func

from app.db.database import Base


class ResponseLog(Base):

    __tablename__ = "response_logs"

    id = Column(Integer, primary_key=True)

    incident_id = Column(
        Integer,
        ForeignKey("incidents.id"),
    )

    action = Column(String)

    status = Column(String)

    executed_by = Column(
        String,
        default="SOCPilot",
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )