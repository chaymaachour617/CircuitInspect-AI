"""
YOLO Detector

Industrial implementation of a YOLO detector.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np
from ultralytics import YOLO

from detection.base_detector import BaseDetector
from detection.detection_result import (
    Detection,
    DetectionResult,
)


class YOLODetector(BaseDetector):
    """
    Industrial YOLO detector.

    This class wraps the Ultralytics YOLO model and
    provides a detector compatible with CircuitInspect AI.
    """

    def __init__(
        self,
        model_path: str | Path,
        confidence_threshold: float = 0.5,
        device: str = "cpu",
    ) -> None:
        """
        Initialize the detector.

        Parameters
        ----------
        model_path : str | Path
            Path to trained YOLO model.

        confidence_threshold : float
            Minimum confidence score.

        device : str
            cpu, cuda, 0...
        """

        super().__init__(
            model_path=str(model_path),
            confidence_threshold=confidence_threshold,
        )

        self.device = device

    # ==========================================================
    # MODEL
    # ==========================================================

    def load_model(self) -> None:
        """
        Load YOLO model.
        """

        model_path = Path(self.model_path)
        workspace_root = Path(__file__).resolve().parents[1]

        candidates = [
            model_path,
            workspace_root / model_path,
            workspace_root / "models" / "best.pt",
            workspace_root / "models" / "last.pt",
            workspace_root / "models" / "test_model.pt",
            Path("models/best.pt"),
            Path("models/last.pt"),
        ]

        resolved_path = None
        for candidate in candidates:
            if candidate.exists() and candidate.is_file():
                resolved_path = candidate
                break

        if resolved_path is not None:
            self.model_path = str(resolved_path)
            self.model = YOLO(str(resolved_path))
        else:
            # Fall back to passing model_path directly to Ultralytics (e.g. yolov8n.pt download)
            try:
                self.model = YOLO(str(self.model_path))
            except Exception as err:
                raise FileNotFoundError(
                    f"Model file not found at '{self.model_path}' and no default model (models/best.pt) was located."
                ) from err


    # ==========================================================
    # PROPERTIES
    # ==========================================================

    @property
    def model_name(self) -> str:
        """
        Return model filename.
        """

        return Path(self.model_path).name

    @property
    def is_ready(self) -> bool:
        """
        Return True if detector is ready.
        """

        return self.is_loaded
            # ==========================================================
    # PREDICTION
    # ==========================================================

    def _predict(
        self,
        image: np.ndarray,
        classes: list[int] | None = None,
    ) -> Any:
        """
        Run YOLO prediction.

        Parameters
        ----------
        image : numpy.ndarray
            Input image.

        classes : list[int] | None
            Restrict prediction to specific classes.

        Returns
        -------
        Any
            Ultralytics prediction results.
        """

        if not self.is_loaded:
            self.load_model()

        return self.model.predict(
            source=image,
            conf=self.confidence_threshold,
            device=self.device,
            classes=classes,
            verbose=False,
        )

    # ==========================================================
    # RESULT CONVERSION
    # ==========================================================

    def _convert_results(
        self,
        results: Any,
    ) -> DetectionResult:
        """
        Convert Ultralytics results into DetectionResult.
        """

        detection_result = DetectionResult()

        if not results:
            return detection_result

        result = results[0]

        detection_result.image_width = result.orig_shape[1]
        detection_result.image_height = result.orig_shape[0]

        # Inference time (milliseconds -> seconds)
        if hasattr(result, "speed"):
            detection_result.inference_time = (
                result.speed.get("inference", 0.0) / 1000
            )

        if result.boxes is None:
            return detection_result

        for box in result.boxes:

            class_id = int(box.cls.item())
            confidence = float(box.conf.item())

            x_min, y_min, x_max, y_max = (
                box.xyxy[0]
                .cpu()
                .numpy()
                .astype(int)
            )

            class_name = result.names.get(
                class_id,
                str(class_id),
            )

            detection = Detection(
                class_id=class_id,
                class_name=class_name,
                confidence=confidence,
                bbox=(
                    x_min,
                    y_min,
                    x_max,
                    y_max,
                ),
            )

            detection_result.add_detection(
                detection
            )

        return detection_result
            # ==========================================================
    # DETECTION
    # ==========================================================

    def detect(
        self,
        image: np.ndarray,
        classes: list[int] | None = None,
    ) -> DetectionResult:
        """
        Detect PCB defects in an image.

        Parameters
        ----------
        image : numpy.ndarray
            Input image.

        classes : list[int] | None
            Restrict prediction to specific classes.

        Returns
        -------
        DetectionResult
        """

        if image is None:
            raise ValueError(
                "Input image is None."
            )

        if not isinstance(image, np.ndarray):
            raise TypeError(
                "Image must be a numpy.ndarray."
            )

        try:

            results = self._predict(
                image=image,
                classes=classes,
            )

            return self._convert_results(
                results
            )

        except Exception as error:

            raise RuntimeError(
                f"YOLO detection failed: {error}"
            ) from error

    # ==========================================================
    # INFORMATION
    # ==========================================================

    def summary(self) -> None:
        """
        Display detector information.
        """

        print("=" * 60)
        print("YOLO DETECTOR")
        print("=" * 60)

        print(f"Model Name : {self.model_name}")
        print(f"Model Path : {self.model_path}")
        print(f"Device     : {self.device}")
        print(
            f"Confidence : "
            f"{self.confidence_threshold}"
        )
        print(f"Loaded     : {self.is_loaded}")
        print(f"Ready      : {self.is_ready}")

        print("=" * 60)