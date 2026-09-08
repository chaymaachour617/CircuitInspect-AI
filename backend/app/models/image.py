from datetime import datetime
from enum import Enum

from sqlalchemy import (
    String,
    Integer,
    BigInteger,
    Boolean,
    DateTime,
    Enum as SQLEnum
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database.database import Base


# ==========================================================
# Image Type
# ==========================================================

class ImageType(str, Enum):

    REFERENCE = "REFERENCE"

    INSPECTION = "INSPECTION"

    DATASET = "DATASET"

    DEFECT = "DEFECT"

    REPORT = "REPORT"


# ==========================================================
# Image Model
# ==========================================================

class Image(Base):

    __tablename__ = "images"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    filename: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    original_filename: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    extension: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    mime_type: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    file_size: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False
    )

    width: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    height: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    checksum: Mapped[str] = mapped_column(
        String(64),
        unique=True,
        nullable=False,
        index=True
    )

    storage_path: Mapped[str] = mapped_column(
        String(500),
        nullable=False
    )

    image_type: Mapped[ImageType] = mapped_column(
        SQLEnum(ImageType),
        nullable=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    uploaded_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    def __repr__(self):

        return (
            f"<Image("
            f"id={self.id}, "
            f"filename='{self.filename}', "
            f"type='{self.image_type.value}')>"
        )