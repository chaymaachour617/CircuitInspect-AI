from pydantic import BaseModel, ConfigDict


class ComponentBase(BaseModel):
    reference: str
    name: str
    component_type: str
    package: str | None = None
    manufacturer: str | None = None
    value: str | None = None
    polarity: bool = False
    geometry_id: int


class ComponentCreate(ComponentBase):
    pass


class ComponentUpdate(BaseModel):
    reference: str | None = None
    name: str | None = None
    component_type: str | None = None
    package: str | None = None
    manufacturer: str | None = None
    value: str | None = None
    polarity: bool | None = None


class ComponentResponse(ComponentBase):
    id: int

    model_config = ConfigDict(from_attributes=True)