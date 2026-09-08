"""
Barcode Service

High-level service responsible for barcode detection.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

import numpy as np

from barcode.barcode_detector import BarcodeDetector
from barcode.barcode_result import BarcodeResult


class BarcodeService:
    """
    High-level Barcode Service.

    This service wraps the barcode detector and exposes
    a simple interface for the inspection engine.
    """

    def __init__(self) -> None:
        """
        Initialize barcode service.
        """

        self.detector = BarcodeDetector()

    # ==========================================================
    # PROCESS
    # ==========================================================

    def process(
        self,
        image: np.ndarray,
    ) -> BarcodeResult:
        """
        Execute barcode detection.

        Parameters
        ----------
        image : ndarray

        Returns
        -------
        BarcodeResult
        """

        return self.detector.detect(image)

    # ==========================================================
    # DETECT
    # ==========================================================

    def detect(
        self,
        image: np.ndarray,
    ) -> BarcodeResult:
        """
        Detect barcode.

        Alias of process() for compatibility
        with the inspection pipeline.
        """

        return self.process(image)

    # ==========================================================
    # INFORMATION
    # ==========================================================

    @property
    def is_ready(self) -> bool:
        """
        Returns whether the detector is ready.
        """

        return self.detector.is_ready

    @property
    def detector_name(self) -> str:
        """
        Returns detector class name.
        """

        return self.detector.__class__.__name__

    def summary(self) -> None:
        """
        Display barcode service information.
        """

        print("=" * 60)
        print("BARCODE SERVICE")
        print("=" * 60)

        print(f"Detector : {self.detector_name}")
        print(f"Ready    : {self.is_ready}")

        print("=" * 60)

        self.detector.summary()

    # ==========================================================
    # STRING
    # ==========================================================

    def __str__(self) -> str:

        return (
            f"BarcodeService("
            f"ready={self.is_ready}"
            f")"
        )