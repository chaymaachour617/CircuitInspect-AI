from datetime import datetime
from pydantic import BaseModel, ConfigDict


class DefectBase(BaseModel):
    defect_type: str
    confidence: float
    severity: str = "Medium"
    description: str | None = None
    image_path: str | None = None

    bbox_x: float
    bbox_y: float
    bbox_width: float
    bbox_height: float

    is_verified: bool = False
    verified_by: str | None = None
    verification_date: datetime | None = None

    inspection_id: int
    component_id: int | None = None


class DefectCreate(DefectBase):
    pass


class DefectUpdate(BaseModel):
    defect_type: str | None = None
    confidence: float | None = None
    severity: str | None = None
    description: str | None = None
    image_path: str | None = None

    bbox_x: float | None = None
    bbox_y: float | None = None
    bbox_width: float | None = None
    bbox_height: float | None = None

    is_verified: bool | None = None
    verified_by: str | None = None
    verification_date: datetime | None = None

    component_id: int | None = None


class DefectResponse(DefectBase):
    id: int

    model_config = ConfigDict(
        from_attributes=True
    )