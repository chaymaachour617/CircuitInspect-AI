from pydantic import BaseModel, ConfigDict
from typing import Optional


class PCBBase(BaseModel):
    pcb_code: str
    model: str
    version: str
    manufacturer: Optional[str] = None
    description: Optional[str] = None
    reference_image: Optional[str] = None


class PCBCreate(PCBBase):
    pass


class PCBUpdate(BaseModel):
    model: Optional[str] = None
    version: Optional[str] = None
    manufacturer: Optional[str] = None
    description: Optional[str] = None
    reference_image: Optional[str] = None


class PCBResponse(PCBBase):
    id: int

    model_config = ConfigDict(from_attributes=True)