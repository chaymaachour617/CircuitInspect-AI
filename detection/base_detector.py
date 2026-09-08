"""
Base Detector

Abstract base class for all PCB defect detectors.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from detection.detection_result import DetectionResult


class BaseDetector(ABC):
    """
    Abstract base detector.

    Every AI detector (YOLO, RT-DETR, Faster R-CNN...)
    must inherit from this class.
    """

    def __init__(
        self,
        model_path: str | None = None,
        confidence_threshold: float = 0.5,
    ) -> None:
        """
        Initialize detector.

        Parameters
        ----------
        model_path : str | None
            Path to trained model.

        confidence_threshold : float
            Minimum confidence score.
        """

        self.model_path = model_path

        self.confidence_threshold = confidence_threshold

        self.model = None

    # ==========================================================
    # MODEL
    # ==========================================================

    @abstractmethod
    def load_model(self) -> None:
        """
        Load AI model.
        """
        ...

    # ==========================================================
    # DETECTION
    # ==========================================================

    @abstractmethod
    def detect(
        self,
        image,
    ) -> DetectionResult:
        """
        Detect objects in an image.

        Parameters
        ----------
        image : numpy.ndarray

        Returns
        -------
        DetectionResult
        """
        ...

    # ==========================================================
    # CONFIGURATION
    # ==========================================================

    def set_confidence(
        self,
        confidence: float,
    ) -> None:
        """
        Update confidence threshold.
        """

        if not 0.0 <= confidence <= 1.0:

            raise ValueError(
                "Confidence must be between 0 and 1."
            )

        self.confidence_threshold = confidence

    def get_confidence(self) -> float:
        """
        Return confidence threshold.
        """

        return self.confidence_threshold

    # ==========================================================
    # INFORMATION
    # ==========================================================

    @property
    def is_loaded(self) -> bool:
        """
        Return True if the model is loaded.
        """

        return self.model is not None

    def summary(self) -> None:
        """
        Display detector information.
        """

        print("=" * 60)

        print("DETECTOR SUMMARY")

        print("=" * 60)

        print(f"Detector     : {self.__class__.__name__}")

        print(f"Model Path   : {self.model_path}")

        print(
            f"Confidence   : "
            f"{self.confidence_threshold}"
        )

        print(f"Loaded       : {self.is_loaded}")

        print("=" * 60)

    def __str__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"model='{self.model_path}', "

            f"confidence={self.confidence_threshold}"

            f")"

        )