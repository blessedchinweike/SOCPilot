from sqlalchemy import Column, Integer, String, DateTime, JSON
from sqlalchemy.sql import func

from app.db.database import Base


class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)

    source = Column(String, nullable=False)

    timestamp = Column(DateTime(timezone=True), nullable=False)

    agent_name = Column(String, nullable=False)

    rule_id = Column(String, nullable=False)

    rule_level = Column(Integer, nullable=False)

    description = Column(String, nullable=False)

    source_ip = Column(String)

    destination_ip = Column(String)

    mitre_technique = Column(String)

    raw_json = Column(JSON)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )