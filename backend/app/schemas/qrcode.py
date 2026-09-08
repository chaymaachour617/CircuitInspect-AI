from pydantic import BaseModel, ConfigDict


class QRCodeBase(BaseModel):
    code: str
    image_path: str | None = None
    pcb_id: int


class QRCodeCreate(QRCodeBase):
    pass


class QRCodeUpdate(BaseModel):
    code: str | None = None
    image_path: str | None = None
    pcb_id: int | None = None


class QRCodeResponse(QRCodeBase):
    id: int

    model_config = ConfigDict(from_attributes=True)