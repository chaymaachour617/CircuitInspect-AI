from pydantic import BaseModel, ConfigDict


class GeometryBase(BaseModel):
    name: str
    roi_type: str
    x: float
    y: float
    width: float
    height: float
    rotation: float = 0
    tolerance: float = 5
    pcb_id: int


class GeometryCreate(GeometryBase):
    pass


class GeometryUpdate(BaseModel):
    name: str | None = None
    roi_type: str | None = None
    x: float | None = None
    y: float | None = None
    width: float | None = None
    height: float | None = None
    rotation: float | None = None
    tolerance: float | None = None


class GeometryResponse(GeometryBase):
    id: int

    model_config = ConfigDict(from_attributes=True)