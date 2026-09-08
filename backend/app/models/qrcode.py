from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.database.database import Base


class QRCode(Base):
    __tablename__ = "qr_codes"

    id = Column(Integer, primary_key=True, index=True)

    code = Column(String(255), unique=True, nullable=False)

    image_path = Column(String(255), nullable=True)

    pcb_id = Column(
        Integer,
        ForeignKey("pcbs.id"),
        nullable=False,
        unique=True
    )

    pcb = relationship(
        "PCB",
        back_populates="qr_code"
    )