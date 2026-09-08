"""
Detection Result

Represents the raw output of an AI object detector.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

import json

from dataclasses import (
    asdict,
    dataclass,
    field,
)

from typing import Iterator, List, Tuple


# ==========================================================
# TYPES
# ==========================================================

BBox = Tuple[int, int, int, int]


# ==========================================================
# DETECTION
# ==========================================================

@dataclass(slots=True)
class Detection:
    """
    Represents one object detected by the AI model.
    """

    class_id: int

    class_name: str

    confidence: float

    bbox: BBox

    # --------------------------------------------------
    # Validation
    # --------------------------------------------------

    def __post_init__(self) -> None:

        if not 0.0 <= self.confidence <= 1.0:

            raise ValueError(
                "Confidence must be between 0 and 1."
            )

        if len(self.bbox) != 4:

            raise ValueError(
                "Bounding box must contain "
                "(x, y, width, height)."
            )

        _, _, width, height = self.bbox

        if width <= 0 or height <= 0:

            raise ValueError(
                "Bounding box dimensions must be positive."
            )

    # --------------------------------------------------
    # Properties
    # --------------------------------------------------

    @property
    def area(self) -> int:
        """
        Bounding box area.
        """

        return self.bbox[2] * self.bbox[3]

    @property
    def center(self) -> tuple[float, float]:
        """
        Bounding box center.
        """

        x, y, width, height = self.bbox

        return (

            x + width / 2,

            y + height / 2,

        )

    # --------------------------------------------------
    # Serialization
    # --------------------------------------------------

    def to_dict(self) -> dict:

        return asdict(self)

    @classmethod
    def from_dict(
        cls,
        data: dict,
    ) -> "Detection":

        return cls(

            class_id=data["class_id"],

            class_name=data["class_name"],

            confidence=data["confidence"],

            bbox=tuple(data["bbox"]),

        )

    # --------------------------------------------------
    # String
    # --------------------------------------------------

    def __str__(self) -> str:

        return (

            f"{self.class_name} "

            f"({self.confidence:.2f})"

        )


# ==========================================================
# DETECTION RESULT
# ==========================================================

@dataclass(slots=True)
class DetectionResult:
    """
    Represents the complete output
    of an AI detector.
    """

    detections: List[Detection] = field(
        default_factory=list
    )

    inference_time: float = 0.0

    image_width: int = 0

    image_height: int = 0

    # --------------------------------------------------
    # Collection
    # --------------------------------------------------

    def add_detection(
        self,
        detection: Detection,
    ) -> None:

        self.detections.append(
            detection
        )

    def clear(self) -> None:

        self.detections.clear()

    # --------------------------------------------------
    # Properties
    # --------------------------------------------------

    @property
    def count(self) -> int:

        return len(
            self.detections
        )

    @property
    def has_detections(self) -> bool:

        return self.count > 0

    @property
    def average_confidence(self) -> float:

        if not self.detections:

            return 0.0

        return (

            sum(

                d.confidence

                for d in self.detections

            )

            / self.count

        )

    # --------------------------------------------------
    # Search
    # --------------------------------------------------

    def filter_by_class(
        self,
        class_name: str,
    ) -> List[Detection]:

        return [

            detection

            for detection in self.detections

            if detection.class_name == class_name

        ]

    # --------------------------------------------------
    # Collection Protocol
    # --------------------------------------------------

    def __len__(self) -> int:

        return self.count

    def __iter__(self) -> Iterator[Detection]:

        return iter(
            self.detections
        )

    def __bool__(self) -> bool:

        return self.has_detections

    # --------------------------------------------------
    # Serialization
    # --------------------------------------------------

    def to_dict(self) -> dict:

        return {

            "detections": [

                detection.to_dict()

                for detection in self.detections

            ],

            "inference_time":

                self.inference_time,

            "image_width":

                self.image_width,

            "image_height":

                self.image_height,

        }

    @classmethod
    def from_dict(
        cls,
        data: dict,
    ) -> "DetectionResult":

        result = cls(

            inference_time=data.get(
                "inference_time",
                0.0,
            ),

            image_width=data.get(
                "image_width",
                0,
            ),

            image_height=data.get(
                "image_height",
                0,
            ),

        )

        result.detections = [

            Detection.from_dict(
                detection
            )

            for detection in data.get(
                "detections",
                [],
            )

        ]

        return result

    def to_json(
        self,
        indent: int = 4,
    ) -> str:

        return json.dumps(

            self.to_dict(),

            indent=indent,

        )

    # --------------------------------------------------
    # String
    # --------------------------------------------------

    def __str__(self) -> str:

        return (

            f"DetectionResult("

            f"detections={self.count}, "

            f"average_confidence={self.average_confidence:.2f}, "

            f"time={self.inference_time:.3f}s"

            f")"

        )