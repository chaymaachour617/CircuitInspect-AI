"""
OCR Service

High-level service responsible for Optical Character Recognition.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

import numpy as np

from ocr.paddle_ocr_engine import PaddleOCREngine
from ocr.ocr_result import OCRResult


class OCRService:
    """
    High-level OCR Service.

    This service wraps the PaddleOCR engine and exposes
    a simple interface for the inspection engine.
    """

    def __init__(
        self,
        language: str = "en",
        use_gpu: bool = False,
    ) -> None:
        """
        Initialize OCR service.
        """

        self.engine = PaddleOCREngine(
            language=language,
            use_gpu=use_gpu,
        )

        self.engine.load_engine()

    # ==========================================================
    # PROCESS
    # ==========================================================

    def process(
        self,
        image: np.ndarray,
    ) -> OCRResult:
        """
        Execute OCR.

        Parameters
        ----------
        image : ndarray

        Returns
        -------
        OCRResult
        """

        return self.engine.read(image)

    # ==========================================================
    # DETECT
    # ==========================================================

    def detect(
        self,
        image: np.ndarray,
    ) -> OCRResult:
        """
        Alias of process().

        Keeps a common API with all
        CircuitInspect services.
        """

        return self.process(image)

    # ==========================================================
    # INFORMATION
    # ==========================================================

    @property
    def is_ready(self) -> bool:
        """
        Returns whether OCR engine is loaded.
        """

        return self.engine.is_loaded

    @property
    def engine_name(self) -> str:
        """
        Returns OCR engine name.
        """

        return self.engine.__class__.__name__

    def summary(self) -> None:
        """
        Display OCR service information.
        """

        print("=" * 60)
        print("OCR SERVICE")
        print("=" * 60)

        print(f"Engine : {self.engine_name}")
        print(f"Ready  : {self.is_ready}")

        print("=" * 60)

        self.engine.summary()

    # ==========================================================
    # STRING
    # ==========================================================

    def __str__(self) -> str:

        return (
            f"OCRService("
            f"ready={self.is_ready}"
            f")"
        )