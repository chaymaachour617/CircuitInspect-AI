"""
Detection Service

High-level service responsible for AI defect detection.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

from pathlib import Path
from typing import Union

import numpy as np

from detection.yolo_detector import YOLODetector
from detection.detection_result import DetectionResult


class DetectionService:
    """
    High-level AI Detection Service.

    This service wraps the YOLO detector and exposes
    a simple interface for the inspection engine.
    """

    def __init__(
        self,
        model_path: Union[str, Path] = "models/best.pt",
        confidence_threshold: float = 0.50,
        lazy_load: bool = False,
    ) -> None:
        """
        Initialize detection service.

        Parameters
        ----------
        model_path : str | Path
            Path to YOLO model.

        confidence_threshold : float
            Minimum confidence threshold.

        lazy_load : bool
            If True, defer model loading until first inference.
        """

        self.detector = YOLODetector(
            model_path=model_path,
            confidence_threshold=confidence_threshold,
        )

        if not lazy_load:
            try:
                self.detector.load_model()
            except Exception as exc:
                print(f"[Warning] DetectionService model load deferred: {exc}")


    # ==========================================================
    # PROCESS
    # ==========================================================

    def process(
        self,
        image: np.ndarray,
    ) -> DetectionResult:
        """
        Execute AI defect detection.

        Parameters
        ----------
        image : ndarray

        Returns
        -------
        DetectionResult
        """

        return self.detector.detect(image)

    # ==========================================================
    # DETECT
    # ==========================================================

    def detect(
        self,
        image: np.ndarray,
    ) -> DetectionResult:
        """
        Detect defects.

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

        return self.detector.is_loaded

    @property
    def model_name(self) -> str:
        """
        Returns detector class name.
        """

        return self.detector.__class__.__name__

    def summary(self) -> None:
        """
        Display detector information.
        """

        print("=" * 60)
        print("DETECTION SERVICE")
        print("=" * 60)

        print(f"Detector : {self.model_name}")
        print(f"Ready    : {self.is_ready}")

        print("=" * 60)

        self.detector.summary()

    # ==========================================================
    # STRING
    # ==========================================================

    def __str__(self) -> str:

        return (
            f"DetectionService("
            f"ready={self.is_ready}"
            f")"
        )