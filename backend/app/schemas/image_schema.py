from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, ConfigDict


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
# Base Schema
# ==========================================================

class ImageBase(BaseModel):

    image_type: ImageType


# ==========================================================
# Upload Schema
# ==========================================================

class ImageCreate(ImageBase):
    pass


# ==========================================================
# Update Schema
# ==========================================================

class ImageUpdate(BaseModel):

    image_type: Optional[ImageType] = None

    is_active: Optional[bool] = None


# ==========================================================
# Response Schema
# ==========================================================

class ImageResponse(BaseModel):

    id: int

    filename: str

    original_filename: str

    extension: str

    mime_type: str

    file_size: int

    width: Optional[int]

    height: Optional[int]

    checksum: str

    storage_path: str

    image_type: ImageType

    is_active: bool

    uploaded_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )