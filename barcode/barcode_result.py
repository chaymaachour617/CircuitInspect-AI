"""
Barcode Result

Represents the output of the barcode detection module.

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
# BARCODE
# ==========================================================

@dataclass(slots=True)
class Barcode:
    """
    Represents one detected barcode.
    """

    barcode_type: str

    value: str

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
    ) -> "Barcode":

        return cls(

            barcode_type=data["barcode_type"],

            value=data["value"],

            confidence=data["confidence"],

            bbox=tuple(data["bbox"]),

        )

    # --------------------------------------------------
    # String
    # --------------------------------------------------

    def __str__(self) -> str:

        return (
            f"{self.barcode_type} "
            f"({self.value})"
        )


# ==========================================================
# BARCODE RESULT
# ==========================================================

@dataclass(slots=True)
class BarcodeResult:
    """
    Represents the output of the barcode module.
    """

    barcodes: List[Barcode] = field(
        default_factory=list
    )

    inference_time: float = 0.0

    image_width: int = 0

    image_height: int = 0

    # --------------------------------------------------
    # Collection
    # --------------------------------------------------

    def add_barcode(
        self,
        barcode: Barcode,
    ) -> None:

        self.barcodes.append(
            barcode
        )

    def clear(self) -> None:

        self.barcodes.clear()

    # --------------------------------------------------
    # Properties
    # --------------------------------------------------

    @property
    def count(self) -> int:

        return len(
            self.barcodes
        )

    @property
    def has_barcodes(self) -> bool:

        return self.count > 0

    @property
    def average_confidence(self) -> float:

        if not self.barcodes:

            return 0.0

        return (
            sum(
                barcode.confidence
                for barcode in self.barcodes
            )
            / self.count
        )

    # --------------------------------------------------
    # Search
    # --------------------------------------------------

    def filter_by_type(
        self,
        barcode_type: str,
    ) -> List[Barcode]:

        return [

            barcode

            for barcode in self.barcodes

            if barcode.barcode_type == barcode_type

        ]

    # --------------------------------------------------
    # Collection Protocol
    # --------------------------------------------------

    def __len__(self) -> int:

        return self.count

    def __iter__(self) -> Iterator[Barcode]:

        return iter(
            self.barcodes
        )

    def __bool__(self) -> bool:

        return self.has_barcodes

    # --------------------------------------------------
    # Serialization
    # --------------------------------------------------

    def to_dict(self) -> dict:

        return {

            "barcodes": [

                barcode.to_dict()

                for barcode in self.barcodes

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
    ) -> "BarcodeResult":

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

        result.barcodes = [

            Barcode.from_dict(
                barcode
            )

            for barcode in data.get(
                "barcodes",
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

            f"BarcodeResult("

            f"barcodes={self.count}, "

            f"average_confidence={self.average_confidence:.2f}, "

            f"time={self.inference_time:.3f}s"

            f")"

        )