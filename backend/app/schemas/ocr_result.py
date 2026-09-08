from pydantic import BaseModel, ConfigDict


class OCRResultBase(BaseModel):

    detected_text: str

    confidence: float

    language: str = "en"

    inspection_id: int


class OCRResultCreate(OCRResultBase):
    pass


class OCRResultUpdate(BaseModel):

    detected_text: str | None = None

    confidence: float | None = None

    language: str | None = None


class OCRResultResponse(OCRResultBase):

    id: int

    model_config = ConfigDict(
        from_attributes=True
    )