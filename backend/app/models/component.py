from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship

from app.database.database import Base


class Component(Base):
    __tablename__ = "components"

    id = Column(Integer, primary_key=True, index=True)

    reference = Column(String(30), nullable=False)      # R15, C3, U1...
    name = Column(String(100), nullable=False)          # STM32F103, 10kΩ...
    component_type = Column(String(50), nullable=False) # IC, Resistor, Capacitor...
    package = Column(String(50), nullable=True)         # 0603, QFP64...
    manufacturer = Column(String(100), nullable=True)
    value = Column(String(100), nullable=True)
    polarity = Column(Boolean, default=False)

    geometry_id = Column(
        Integer,
        ForeignKey("geometries.id"),
        nullable=False,
        unique=True
    )

    geometry = relationship(
        "Geometry",
        back_populates="component"
    )
    defects = relationship(
    "Defect",
    back_populates="component"
)