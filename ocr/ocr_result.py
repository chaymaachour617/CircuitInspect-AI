"""
OCR Result

Represents the raw output of an OCR engine.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

import json

from dataclasses import (
    dataclass,
    field,
    asdict,
)

from typing import (
    Iterator,
    List,
    Tuple,
)


# ==========================================================
# TYPES
# ==========================================================

BBox = Tuple[int, int, int, int]


# ==========================================================
# OCR TEXT
# ==========================================================

@dataclass(slots=True)
class OCRText:
    """
    Represents one recognized text.
    """

    text: str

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

        return self.bbox[2] * self.bbox[3]

    @property
    def center(self) -> tuple[float, float]:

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
    ) -> "OCRText":

        return cls(

            text=data["text"],

            confidence=data["confidence"],

            bbox=tuple(data["bbox"]),

        )

    # --------------------------------------------------
    # String
    # --------------------------------------------------

    def __str__(self) -> str:

        return (

            f"{self.text} "

            f"({self.confidence:.2f})"

        )
    # ==========================================================
# OCR RESULT
# ==========================================================

@dataclass(slots=True)
class OCRResult:
    """
    Represents the complete OCR output.
    """

    texts: List[OCRText] = field(
        default_factory=list
    )

    inference_time: float = 0.0

    image_width: int = 0

    image_height: int = 0

    # --------------------------------------------------
    # Collection
    # --------------------------------------------------

    def add_text(
        self,
        text: OCRText,
    ) -> None:

        self.texts.append(text)

    def clear(self) -> None:

        self.texts.clear()

    # --------------------------------------------------
    # Properties
    # --------------------------------------------------

    @property
    def count(self) -> int:

        return len(self.texts)

    @property
    def has_text(self) -> bool:

        return self.count > 0

    @property
    def average_confidence(self) -> float:

        if not self.texts:

            return 0.0

        return (

            sum(

                text.confidence

                for text in self.texts

            )

            / self.count

        )

    # --------------------------------------------------
    # Collection Protocol
    # --------------------------------------------------

    def __len__(self) -> int:

        return self.count

    def __iter__(self) -> Iterator[OCRText]:

        return iter(self.texts)

    def __getitem__(
        self,
        index: int,
    ) -> OCRText:

        return self.texts[index]

    def __bool__(self) -> bool:

        return self.has_text

    # --------------------------------------------------
    # Serialization
    # --------------------------------------------------

    def to_dict(self) -> dict:

        return {

            "texts": [

                text.to_dict()

                for text in self.texts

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
    ) -> "OCRResult":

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

        result.texts = [

            OCRText.from_dict(
                text
            )

            for text in data.get(
                "texts",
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

            "OCRResult("

            f"texts={self.count}, "

            f"time={self.inference_time:.3f}s"

            ")"

        )

    # --------------------------------------------------
    # Summary
    # --------------------------------------------------

    def summary(self) -> None:

        print("=" * 60)
        print("OCR RESULT")
        print("=" * 60)

        print(f"Texts              : {self.count}")
        print(f"Average Confidence : {self.average_confidence:.3f}")
        print(f"Image Size         : {self.image_width} x {self.image_height}")
        print(f"Inference Time     : {self.inference_time:.3f}s")

        print("-" * 60)

        for text in self.texts:

            print(
                f"{text.text:<20}"
                f"{text.confidence:.3f}"
            )

        print("=" * 60)