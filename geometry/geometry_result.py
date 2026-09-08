"""
Geometry Result

Represents the output of the PCB geometry module.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

import json

from dataclasses import (
    dataclass,
    asdict,
)

import numpy as np


@dataclass(slots=True)
class GeometryResult:
    """
    Result returned by the geometry engine.
    """

    # ==========================================================
    # STATUS
    # ==========================================================

    success: bool = False

    processing_time: float = 0.0

    # ==========================================================
    # IMAGE
    # ==========================================================

    image_width: int = 0

    image_height: int = 0

    aligned_image: np.ndarray | None = None

    difference_image: np.ndarray | None = None

    # ==========================================================
    # FEATURE MATCHING
    # ==========================================================

    keypoints_reference: int = 0

    keypoints_target: int = 0

    matches: int = 0

    good_matches: int = 0

    # ==========================================================
    # HOMOGRAPHY
    # ==========================================================

    homography_matrix: np.ndarray | None = None

    alignment_score: float = 0.0

    # ==========================================================
    # TRANSFORMATION
    # ==========================================================

    rotation_angle: float = 0.0

    translation_x: float = 0.0

    translation_y: float = 0.0

    scale: float = 1.0

    # ==========================================================
    # VALIDATION
    # ==========================================================

    def __post_init__(self) -> None:

        if self.processing_time < 0:

            raise ValueError(
                "Processing time must be positive."
            )

        if not (
            0.0 <= self.alignment_score <= 1.0
        ):

            raise ValueError(
                "Alignment score must be between 0 and 1."
            )

    # ==========================================================
    # INFORMATION
    # ==========================================================

    @property
    def is_aligned(self) -> bool:

        return self.success

    @property
    def has_difference_image(self) -> bool:

        return self.difference_image is not None

    @property
    def has_aligned_image(self) -> bool:

        return self.aligned_image is not None

    @property
    def has_homography(self) -> bool:

        return self.homography_matrix is not None

    # ==========================================================
    # SERIALIZATION
    # ==========================================================

    def to_dict(self) -> dict:

        data = asdict(self)

        data["aligned_image"] = (
            self.aligned_image is not None
        )

        data["difference_image"] = (
            self.difference_image is not None
        )

        data["homography_matrix"] = (
            self.homography_matrix.tolist()
            if self.homography_matrix is not None
            else None
        )

        return data

    @classmethod
    def from_dict(
        cls,
        data: dict,
    ) -> "GeometryResult":

        result = cls()

        result.success = data.get(
            "success",
            False,
        )

        result.processing_time = data.get(
            "processing_time",
            0.0,
        )

        result.image_width = data.get(
            "image_width",
            0,
        )

        result.image_height = data.get(
            "image_height",
            0,
        )

        result.keypoints_reference = data.get(
            "keypoints_reference",
            0,
        )

        result.keypoints_target = data.get(
            "keypoints_target",
            0,
        )

        result.matches = data.get(
            "matches",
            0,
        )

        result.good_matches = data.get(
            "good_matches",
            0,
        )

        result.alignment_score = data.get(
            "alignment_score",
            0.0,
        )

        result.rotation_angle = data.get(
            "rotation_angle",
            0.0,
        )

        result.translation_x = data.get(
            "translation_x",
            0.0,
        )

        result.translation_y = data.get(
            "translation_y",
            0.0,
        )

        result.scale = data.get(
            "scale",
            1.0,
        )

        matrix = data.get(
            "homography_matrix"
        )

        if matrix is not None:

            result.homography_matrix = np.array(
                matrix
            )

        return result

    def to_json(
        self,
        indent: int = 4,
    ) -> str:

        return json.dumps(
            self.to_dict(),
            indent=indent,
        )

    # ==========================================================
    # STRING
    # ==========================================================

    def __str__(self) -> str:

        return (

            "GeometryResult("

            f"success={self.success}, "

            f"score={self.alignment_score:.3f}, "

            f"matches={self.good_matches}/{self.matches}, "

            f"time={self.processing_time:.3f}s"

            ")"

        )

    def summary(self) -> None:

        print("=" * 60)

        print("GEOMETRY RESULT")

        print("=" * 60)

        print(f"Success            : {self.success}")

        print(
            f"Image Size         : "
            f"{self.image_width} x {self.image_height}"
        )

        print(
            f"Keypoints          : "
            f"{self.keypoints_reference} / "
            f"{self.keypoints_target}"
        )

        print(f"Matches            : {self.matches}")

        print(f"Good Matches       : {self.good_matches}")

        print(
            f"Alignment Score    : "
            f"{self.alignment_score:.3f}"
        )

        print(
            f"Rotation           : "
            f"{self.rotation_angle:.2f}°"
        )

        print(
            f"Translation        : "
            f"({self.translation_x:.2f}, "
            f"{self.translation_y:.2f})"
        )

        print(
            f"Processing Time    : "
            f"{self.processing_time:.3f}s"
        )

        print("=" * 60)