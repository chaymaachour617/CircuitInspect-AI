from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    ForeignKey,
    Text,
    Boolean,
    DateTime
)

from sqlalchemy.orm import relationship
from datetime import datetime

from app.database.database import Base


class Defect(Base):

    __tablename__ = "defects"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    # Type de défaut détecté
    defect_type = Column(
        String(100),
        nullable=False
    )

    # Niveau de confiance du modèle IA
    confidence = Column(
        Float,
        nullable=False
    )

    # Gravité du défaut
    severity = Column(
        String(20),
        default="Medium"
    )

    # Description libre
    description = Column(
        Text,
        nullable=True
    )

    # Image du défaut (capture annotée)
    image_path = Column(
        String(255),
        nullable=True
    )

    # Coordonnées de la bounding box
    bbox_x = Column(
        Float,
        nullable=False
    )

    bbox_y = Column(
        Float,
        nullable=False
    )

    bbox_width = Column(
        Float,
        nullable=False
    )

    bbox_height = Column(
        Float,
        nullable=False
    )

    # Validation humaine
    is_verified = Column(
        Boolean,
        default=False
    )

    verified_by = Column(
        String(100),
        nullable=True
    )

    verification_date = Column(
        DateTime,
        nullable=True
    )

    # Relations

    inspection_id = Column(
        Integer,
        ForeignKey("inspections.id"),
        nullable=False
    )

    component_id = Column(
        Integer,
        ForeignKey("components.id"),
        nullable=True
    )

    inspection = relationship(
        "Inspection",
        back_populates="defects"
    )

    component = relationship(
        "Component",
        back_populates="defects"
    )