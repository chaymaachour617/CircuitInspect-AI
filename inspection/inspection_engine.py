"""
Inspection Engine

Central orchestrator of CircuitInspect AI.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

import time
import numpy as np

from services.geometry_service import GeometryService
from services.detection_service import DetectionService
from services.barcode_service import BarcodeService
from services.ocr_service import OCRService

from inspection.inspection_result import InspectionResult
from inspection.enums import InspectionStatus


class InspectionEngine:
    """
    Central inspection engine.

    Executes the complete PCB inspection pipeline.
    """

    def __init__(
        self,
        geometry_service: GeometryService,
        detection_service: DetectionService,
        barcode_service: BarcodeService,
        ocr_service: OCRService,
    ) -> None:

        self.geometry_service = geometry_service
        self.detection_service = detection_service
        self.barcode_service = barcode_service
        self.ocr_service = ocr_service

    # ==========================================================
    # INSPECTION
    # ==========================================================

    def inspect(
        self,
        image: np.ndarray,
        golden_image: np.ndarray,
        pcb_id: str = "",
        image_name: str = "",
    ) -> InspectionResult:
        """
        Execute the complete inspection pipeline.
        """

        start = time.perf_counter()

        result = InspectionResult()

        result.pcb_id = pcb_id
        result.image_name = image_name

        # ------------------------------------------------------
        # Geometry
        # ------------------------------------------------------

        result.geometry_result = self.geometry_service.process(

            image=image,

            golden_image=golden_image,

        )

        # ------------------------------------------------------
        # Barcode
        # ------------------------------------------------------

        result.barcode_result = self.barcode_service.process(
            image
        )

        # ------------------------------------------------------
        # OCR
        # ------------------------------------------------------

        result.ocr_result = self.ocr_service.process(
            image
        )

        # ------------------------------------------------------
        # Detection
        # ------------------------------------------------------

        result.detection_result = self.detection_service.process(
            image
        )

        # ------------------------------------------------------
        # Total processing time
        # ------------------------------------------------------

        result.processing_time = (
            time.perf_counter() - start
        )

        # ------------------------------------------------------
        # Status
        # ------------------------------------------------------

        if result.detection_count > 0:

            result.status = InspectionStatus.FAILED

        else:

            result.status = InspectionStatus.PASSED

        return result

    # ==========================================================
    # SUMMARY
    # ==========================================================

    def summary(self) -> None:

        print("=" * 60)
        print("INSPECTION ENGINE")
        print("=" * 60)

        print(
            f"Geometry : {self.geometry_service.__class__.__name__}"
        )

        print(
            f"Detection : {self.detection_service.__class__.__name__}"
        )

        print(
            f"Barcode : {self.barcode_service.__class__.__name__}"
        )

        print(
            f"OCR : {self.ocr_service.__class__.__name__}"
        )

        print("=" * 60)

    # ==========================================================
    # STRING
    # ==========================================================

    def __str__(self) -> str:

        return (

            "InspectionEngine("

            f"geometry={self.geometry_service.__class__.__name__}, "

            f"detection={self.detection_service.__class__.__name__}, "

            f"barcode={self.barcode_service.__class__.__name__}, "

            f"ocr={self.ocr_service.__class__.__name__}"

            ")"

        )