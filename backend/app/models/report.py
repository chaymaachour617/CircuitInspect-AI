from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey
)

from sqlalchemy.orm import relationship
from datetime import datetime

from app.database.database import Base


class Report(Base):

    __tablename__ = "reports"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    overall_result = Column(
        String(20),
        nullable=False
    )

    ai_summary = Column(
        Text,
        nullable=True
    )

    recommendations = Column(
        Text,
        nullable=True
    )

    pdf_path = Column(
        String(255),
        nullable=True
    )

    generated_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    inspection_id = Column(
        Integer,
        ForeignKey("inspections.id"),
        unique=True,
        nullable=False
    )

    inspection = relationship(
        "Inspection",
        back_populates="report"
    )