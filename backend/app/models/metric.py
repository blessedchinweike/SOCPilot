from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    DateTime,
)

from sqlalchemy.sql import func

from app.db.database import Base


class Metric(Base):

    __tablename__ = "metrics"

    id = Column(Integer, primary_key=True)

    component = Column(
        String(100),
        nullable=False,
    )

    metric = Column(
        String(100),
        nullable=False,
    )

    value = Column(
        Float,
        nullable=False,
    )

    unit = Column(
        String(50),
        default="ms",
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )