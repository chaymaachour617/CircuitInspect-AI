from datetime import datetime
from pydantic import BaseModel, ConfigDict


class ReportBase(BaseModel):
    overall_result: str
    ai_summary: str | None = None
    recommendations: str | None = None
    pdf_path: str | None = None
    inspection_id: int


class ReportCreate(ReportBase):
    pass


class ReportUpdate(BaseModel):
    overall_result: str | None = None
    ai_summary: str | None = None
    recommendations: str | None = None
    pdf_path: str | None = None


class ReportResponse(ReportBase):
    id: int
    generated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )