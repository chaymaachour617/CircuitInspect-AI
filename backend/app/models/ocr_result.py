from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.database.database import Base


class OCRResult(Base):

    __tablename__ = "ocr_results"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    detected_text = Column(
        String(500),
        nullable=False
    )

    confidence = Column(
        Float,
        nullable=False
    )

    language = Column(
        String(30),
        default="en"
    )

    inspection_id = Column(
        Integer,
        ForeignKey("inspections.id"),
        nullable=False
    )

    inspection = relationship(
        "Inspection",
        back_populates="ocr_results"
    )