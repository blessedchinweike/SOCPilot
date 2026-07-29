from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.database import Base


class Alert(Base):

    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True)

    incident_id = Column(
        Integer,
        ForeignKey("incidents.id"),
        nullable=True,
    )

    wazuh_id = Column(String(100), unique=True)

    source = Column(String)

    timestamp = Column(DateTime(timezone=True))

    rule_id = Column(String(50))

    rule_level = Column(Integer)

    description = Column(Text)

    agent = Column(String(100))

    agent_name = Column(String(100))

    hostname = Column(String(150))

    source_ip = Column(String(100))

    destination_ip = Column(String(100))

    source_port = Column(String(20))

    destination_port = Column(String(20))

    protocol = Column(String(20))

    username = Column(String(100))

    domain = Column(String(100))

    logon_type = Column(String(50))

    mitre_id = Column(String(100))

    mitre_technique = Column(String(200))

    mitre_name = Column(String(200))

    mitre_tactic = Column(String(200))

    process_name = Column(String(300))

    parent_process = Column(String(300))

    command_line = Column(Text)

    file_path = Column(Text)

    sha256 = Column(String(200))

    md5 = Column(String(100))

    registry_key = Column(Text)

    registry_value = Column(Text)

    event_id = Column(String(50))

    raw_json = Column(Text)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    incident = relationship(
        "Incident",
        back_populates="alerts",
    )