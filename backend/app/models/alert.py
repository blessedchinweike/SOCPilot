from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Text,
    ForeignKey,
)
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.db.database import Base


class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)

    # -----------------------------
    # Incident Relationship
    # -----------------------------

    incident_id = Column(
        Integer,
        ForeignKey("incidents.id"),
        nullable=True,
    )

    # -----------------------------
    # Wazuh Metadata
    # -----------------------------

    wazuh_id = Column(
        String(100),
        unique=True,
        index=True,
    )

    source = Column(String, nullable=False)

    timestamp = Column(DateTime(timezone=True))

    # -----------------------------
    # Rule
    # -----------------------------

    rule_id = Column(String(50))

    rule_level = Column(Integer)

    description = Column(Text)

    # -----------------------------
    # Agent
    # -----------------------------

    agent = Column(String(100))

    agent_name = Column(String(100))

    hostname = Column(String(150))

    # -----------------------------
    # Network
    # -----------------------------

    source_ip = Column(String(100))

    destination_ip = Column(String(100))

    source_port = Column(String(20))

    destination_port = Column(String(20))

    protocol = Column(String(20))

    # -----------------------------
    # User
    # -----------------------------

    username = Column(String(100))

    domain = Column(String(100))

    logon_type = Column(String(50))

    # -----------------------------
    # MITRE
    # -----------------------------

    mitre_id = Column(String(100))

    mitre_technique = Column(String(200))

    mitre_name = Column(String(200))

    mitre_tactic = Column(String(200))

    # -----------------------------
    # Process
    # -----------------------------

    process_name = Column(String(300))

    parent_process = Column(String(300))

    command_line = Column(Text)

    # -----------------------------
    # File Integrity
    # -----------------------------

    file_path = Column(Text)

    sha256 = Column(String(200))

    md5 = Column(String(100))

    # -----------------------------
    # Registry
    # -----------------------------

    registry_key = Column(Text)

    registry_value = Column(Text)

    # -----------------------------
    # Windows Event
    # -----------------------------

    event_id = Column(String(50))

    # -----------------------------
    # Raw Event
    # -----------------------------

    raw_json = Column(Text)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    # -----------------------------
    # Relationships
    # -----------------------------

    incident = relationship(
        "Incident",
        back_populates="alerts",
    )