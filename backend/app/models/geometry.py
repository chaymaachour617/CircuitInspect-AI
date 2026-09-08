from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship

from app.database.database import Base


class Geometry(Base):
    __tablename__ = "geometries"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    roi_type = Column(String(50), nullable=False)

    x = Column(Float, nullable=False)

    y = Column(Float, nullable=False)

    width = Column(Float, nullable=False)

    height = Column(Float, nullable=False)

    rotation = Column(Float, default=0)

    tolerance = Column(Float, default=5)

    pcb_id = Column(
        Integer,
        ForeignKey("pcbs.id"),
        nullable=False
    )

    pcb = relationship(
        "PCB",
        back_populates="geometries"
    )
    component = relationship(
    "Component",
    back_populates="geometry",
    uselist=False,
    cascade="all, delete-orphan"
)

   