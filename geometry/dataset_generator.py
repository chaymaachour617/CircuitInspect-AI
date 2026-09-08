"""
Geometry Dataset Generator

Generate geometric transformations for testing
the Geometry Engine.

Author : chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path

import cv2
import numpy as np


class GeometryDatasetGenerator:
    """
    Generate transformed PCB images for testing.
    """

    def __init__(self, output_dir: Path):

        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

    # ======================================================
    # Rotation
    # ======================================================

    @staticmethod
    def rotate(image, angle):

        h, w = image.shape[:2]

        center = (w / 2, h / 2)

        matrix = cv2.getRotationMatrix2D(
            center,
            angle,
            1.0
        )

        return cv2.warpAffine(
            image,
            matrix,
            (w, h)
        )

    # ======================================================
    # Translation
    # ======================================================

    @staticmethod
    def translate(image, tx, ty):

        h, w = image.shape[:2]

        matrix = np.float32(
            [
                [1, 0, tx],
                [0, 1, ty]
            ]
        )

        return cv2.warpAffine(
            image,
            matrix,
            (w, h)
        )

    # ======================================================
    # Scale
    # ======================================================

    @staticmethod
    def scale(image, factor):

        h, w = image.shape[:2]

        return cv2.resize(
            image,
            None,
            fx=factor,
            fy=factor,
            interpolation=cv2.INTER_LINEAR
        )

    # ======================================================
    # Save
    # ======================================================

    def save(self, image, filename):

        output_path = self.output_dir / filename

        cv2.imwrite(
            str(output_path),
            image
        )

        return output_path