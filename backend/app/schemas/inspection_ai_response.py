from pydantic import BaseModel
from typing import List


class DetectionResponse(BaseModel):
    class_name: str
    confidence: float
    bbox: List[int]


class GeometryResponse(BaseModel):
    aligned: bool
    score: float


class OCRResponse(BaseModel):
    text: str
    confidence: float


class InspectionAIResponse(BaseModel):

    status: str

    processing_time: float

    geometry: GeometryResponse

    detections: List[DetectionResponse]

    ocr: List[OCRResponse]

    barcode_count: int