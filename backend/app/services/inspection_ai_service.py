"""
Inspection AI Service

High-level service connecting FastAPI with
the CircuitInspect Inspection Engine.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

import numpy as np

from geometry.config import GeometryConfig

from services.geometry_service import GeometryService
from services.detection_service import DetectionService
from services.barcode_service import BarcodeService
from services.ocr_service import OCRService

from inspection.inspection_engine import InspectionEngine


class InspectionAIService:
    """
    High-level AI inspection service.
    """

    def __init__(self):

        geometry_service = GeometryService(
            GeometryConfig()
        )

        detection_service = DetectionService(
            model_path="models/best.pt"
        )


        barcode_service = BarcodeService()

        ocr_service = OCRService()

        self.engine = InspectionEngine(

            geometry_service=geometry_service,

            detection_service=detection_service,

            barcode_service=barcode_service,

            ocr_service=ocr_service,

        )

    # ==========================================================
    # RUN INSPECTION
    # ==========================================================

    def run(
        self,
        image: np.ndarray,
        golden_image: np.ndarray,
    ):

        return self.engine.inspect(

            image=image,

            golden_image=golden_image,

            pcb_id="",

            image_name="uploaded_image",

        )