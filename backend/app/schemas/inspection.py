from datetime import datetime
from pydantic import BaseModel, ConfigDict


class InspectionBase(BaseModel):
    status: str = "Pending"
    image_path: str
    execution_time: float = 0
    pcb_id: int


class InspectionCreate(InspectionBase):
    pass


class InspectionUpdate(BaseModel):
    status: str | None = None
    image_path: str | None = None
    execution_time: float | None = None
    pcb_id: int | None = None


class InspectionResponse(InspectionBase):
    id: int
    inspection_date: datetime

    model_config = ConfigDict(from_attributes=True)