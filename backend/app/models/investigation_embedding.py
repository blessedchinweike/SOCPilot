from sqlalchemy import (
    Column,
    Integer,
    ForeignKey,
    DateTime,
)

from sqlalchemy.sql import func

from sqlalchemy.orm import relationship

from pgvector.sqlalchemy import Vector

from app.db.database import Base


class InvestigationEmbedding(Base):

    __tablename__ = "investigation_embeddings"

    id = Column(Integer, primary_key=True)

    investigation_id = Column(
        Integer,
        ForeignKey(
            "investigations.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        unique=True,
    )

    embedding = Column(
        Vector(1024)
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    investigation = relationship(
        "Investigation",
        back_populates="embedding",
    )