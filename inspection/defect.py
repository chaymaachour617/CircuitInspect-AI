"""
Inspection Defect Entity

Business entity representing a detected PCB defect.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Optional, Tuple
import json

from inspection.enums import (
    DefectCategory,
    DefectSeverity,
    DetectionSource,
)


BBox = Tuple[int, int, int, int]


@dataclass
class Defect:
    """
    Represents a detected defect.

    Parameters
    ----------
    id : int
        Unique defect identifier.

    name : str
        Defect name.

    category : DefectCategory
        Defect category.

    severity : DefectSeverity
        Defect severity.

    confidence : float
        Detection confidence.

    bbox : tuple
        Bounding box (x, y, width, height).

    source : DetectionSource
        Detection module.

    description : str
        Human-readable description.

    recommendation : str
        Recommended corrective action.

    roi_path : str | None
        Path to saved ROI image.
    """

    id: int

    name: str

    category: DefectCategory

    severity: DefectSeverity

    confidence: float

    bbox: BBox

    source: DetectionSource

    description: str = ""

    recommendation: str = ""

    roi_path: Optional[str] = None

    def __post_init__(self):
        """
        Validate object after initialization.
        """

        if self.id < 0:
            raise ValueError(
                "Defect id must be positive."
            )

        if not self.name.strip():
            raise ValueError(
                "Defect name cannot be empty."
            )

        if not (
            0.0 <= self.confidence <= 1.0
        ):
            raise ValueError(
                "Confidence must be between 0 and 1."
            )

        if len(self.bbox) != 4:
            raise ValueError(
                "Bounding box must contain "
                "(x, y, width, height)."
            )

        x, y, w, h = self.bbox

        if w <= 0 or h <= 0:
            raise ValueError(
                "Bounding box dimensions "
                "must be positive."
            )

    # --------------------------------------------------
    # Geometry
    # --------------------------------------------------

    @property
    def x(self):
        return self.bbox[0]

    @property
    def y(self):
        return self.bbox[1]

    @property
    def width(self):
        return self.bbox[2]

    @property
    def height(self):
        return self.bbox[3]

    @property
    def area(self):
        """
        Bounding box area.
        """
        return self.width * self.height

    @property
    def center(self):
        """
        Bounding box center.
        """
        cx = self.x + self.width / 2
        cy = self.y + self.height / 2

        return (cx, cy)

    # --------------------------------------------------
    # Serialization
    # --------------------------------------------------

    def to_dict(self):
        """
        Convert object to dictionary.
        """

        data = asdict(self)

        data["category"] = self.category.value
        data["severity"] = self.severity.value
        data["source"] = self.source.value

        return data

    @classmethod
    def from_dict(
        cls,
        data: dict
    ):
        """
        Create Defect from dictionary.
        """

        return cls(
            id=data["id"],
            name=data["name"],
            category=DefectCategory(
                data["category"]
            ),
            severity=DefectSeverity(
                data["severity"]
            ),
            confidence=data["confidence"],
            bbox=tuple(data["bbox"]),
            source=DetectionSource(
                data["source"]
            ),
            description=data.get(
                "description",
                ""
            ),
            recommendation=data.get(
                "recommendation",
                ""
            ),
            roi_path=data.get(
                "roi_path"
            ),
        )

    def to_json(
        self,
        indent: int = 4
    ):
        """
        Convert object to JSON.
        """

        return json.dumps(
            self.to_dict(),
            indent=indent
        )

    # --------------------------------------------------
    # Display
    # --------------------------------------------------

    def __str__(self):
        return (
            f"Defect("
            f"id={self.id}, "
            f"name='{self.name}', "
            f"severity='{self.severity.value}', "
            f"confidence={self.confidence:.2f}"
            f")"
        )