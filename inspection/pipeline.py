"""
Inspection Pipeline

High-level pipeline for PCB inspection.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

from pathlib import Path

import cv2

from inspection.inspection_engine import InspectionEngine
from inspection.inspection_result import InspectionResult


class InspectionPipeline:
    """
    High-level PCB inspection pipeline.

    Responsibilities
    ----------------
    - Load images
    - Validate inputs
    - Call InspectionEngine
    - Return InspectionResult
    """

    def __init__(
        self,
        engine: InspectionEngine,
    ) -> None:

        self.engine = engine

    # =====================================================
    # RUN
    # =====================================================

    def run(
        self,
        pcb_code: str,
        image_path: str | Path,
        golden_path: str | Path,
        model: str = "",
        version: str = "",
        manufacturer: str = "",
    ) -> InspectionResult:
        """
        Execute the complete inspection pipeline.
        """

        image = self._load_image(image_path)

        golden = self._load_image(golden_path)

        result = self.engine.inspect(

            pcb_code=pcb_code,

            image=image,

            golden_image=golden,

            model=model,

            version=version,

            manufacturer=manufacturer,

        )

        return result

    # =====================================================
    # IMAGE LOADING
    # =====================================================

    @staticmethod
    def _load_image(
        image_path: str | Path,
    ):

        image = cv2.imread(str(image_path))

        if image is None:

            raise FileNotFoundError(

                f"Cannot load image: {image_path}"

            )

        return image

    # =====================================================
    # INFORMATION
    # =====================================================

    def summary(self):

        print("=" * 60)

        print("INSPECTION PIPELINE")

        print("=" * 60)

        print(self.engine)

        print("=" * 60)

    def __str__(self):

        return (

            "InspectionPipeline("

            "engine="

            f"{self.engine}"

            ")"

        )