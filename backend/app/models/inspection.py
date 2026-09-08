from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    DateTime,
    ForeignKey
)

from sqlalchemy.orm import relationship
from datetime import datetime

from app.database.database import Base
from sqlalchemy import ForeignKey



class Inspection(Base):

    __tablename__ = "inspections"

    id = Column(Integer, primary_key=True, index=True)

    status = Column(
        String(30),
        default="Pending"
    )

    image_path = Column(
        String(255),
        nullable=False
    )

    inspection_date = Column(
        DateTime,
        default=datetime.utcnow
    )

    execution_time = Column(
        Float,
        default=0
    )

    pcb_id = Column(
        Integer,
        ForeignKey("pcbs.id"),
        nullable=False
    )

    pcb = relationship(
        "PCB",
        back_populates="inspections"
    )
    ocr_results = relationship(
    "OCRResult",
    back_populates="inspection",
    cascade="all, delete-orphan"
    )
    defects = relationship(
    "Defect",
    back_populates="inspection",
    cascade="all, delete-orphan"
    )
    report = relationship(
    "Report",
    back_populates="inspection",
    uselist=False,
    cascade="all, delete-orphan"
    )
    user_id = Column(
    Integer,
    ForeignKey("users.id"),
    nullable=True
    )

    user = relationship(
    "User",
    back_populates="inspections"
    )