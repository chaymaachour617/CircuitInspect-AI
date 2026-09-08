from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.database.database import Base


class PCB(Base):
    __tablename__ = "pcbs"

    id = Column(Integer, primary_key=True, index=True)
    pcb_code = Column(String(100), unique=True, nullable=False)
    model = Column(String(100), nullable=False)
    version = Column(String(50), nullable=False)
    manufacturer = Column(String(100), nullable=True)
    description = Column(String(255), nullable=True)
    reference_image = Column(String(255), nullable=True)

    qr_code = relationship(
        "QRCode",
        back_populates="pcb",
        uselist=False,
        cascade="all, delete-orphan"
    )
    geometries = relationship(
    "Geometry",
    back_populates="pcb",
    cascade="all, delete-orphan"
)
    inspections = relationship(
    "Inspection",
    back_populates="pcb",
    cascade="all, delete-orphan"
)
"""     ocr_results = relationship(
    "OCRResult",
    back_populates="inspection",
    cascade="all, delete-orphan"
) """