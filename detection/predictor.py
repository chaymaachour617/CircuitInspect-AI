"""
Predictor

High-level interface for PCB defect prediction.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

from pathlib import Path

import cv2
import numpy as np

from detection.detection_result import DetectionResult
from detection.yolo_detector import YOLODetector


class Predictor:
    """
    High-level prediction interface.
    """

    def __init__(
        self,
        detector: YOLODetector,
    ) -> None:

        self.detector = detector

    # ==========================================================
    # IMAGE
    # ==========================================================

    def predict(
        self,
        image: np.ndarray,
        classes: list[int] | None = None,
    ) -> DetectionResult:
        """
        Predict defects from an image.
        """

        return self.detector.detect(

            image=image,

            classes=classes,

        )

    # ==========================================================
    # FILE
    # ==========================================================

    def predict_file(
        self,
        image_path: str | Path,
        classes: list[int] | None = None,
    ) -> DetectionResult:
        """
        Predict defects from an image file.
        """

        image_path = Path(image_path)

        if not image_path.exists():

            raise FileNotFoundError(

                f"Image not found: {image_path}"

            )

        image = cv2.imread(

            str(image_path)

        )

        if image is None:

            raise ValueError(

                f"Cannot read image: {image_path}"

            )

        return self.predict(

            image=image,

            classes=classes,

        )

    # ==========================================================
    # SUMMARY
    # ==========================================================

    def summary(self) -> None:

        print("=" * 60)

        print("PREDICTOR")

        print("=" * 60)

        print(self.detector)

        print("=" * 60)