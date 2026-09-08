"""
Geometry Difference Engine

Compute the visual differences between
a Golden PCB and an aligned PCB.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path

import cv2
import numpy as np


class GeometryDifference:
    """
    Difference Engine.

    Responsibilities
    ----------------
    - Compute absolute difference
    - Convert to grayscale
    - Threshold
    - Morphological filtering
    - Find contours
    - Draw bounding boxes
    - Save images
    """

    def __init__(
        self,
        threshold=30,
        min_area=50,
        kernel_size=3
    ):
        """
        Parameters
        ----------
        threshold : int
            Binary threshold.

        min_area : int
            Minimum contour area.

        kernel_size : int
            Morphological kernel size.
        """

        self.threshold = threshold
        self.min_area = min_area
        self.kernel_size = kernel_size

    # ======================================================
    # Difference
    # ======================================================

    @staticmethod
    def compute_difference(
        golden,
        aligned
    ):
        """
        Compute absolute difference.
        """

        return cv2.absdiff(
            golden,
            aligned
        )

    # ======================================================
    # Gray
    # ======================================================

    @staticmethod
    def to_grayscale(
        image
    ):
        """
        Convert image to grayscale.
        """

        return cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY
        )

    # ======================================================
    # Threshold
    # ======================================================

    def apply_threshold(
        self,
        gray
    ):
        """
        Binary threshold.
        """

        _, binary = cv2.threshold(
            gray,
            self.threshold,
            255,
            cv2.THRESH_BINARY
        )

        return binary

    # ======================================================
    # Morphology
    # ======================================================

    def morphology(
        self,
        binary
    ):
        """
        Remove noise.
        """

        kernel = np.ones(
            (
                self.kernel_size,
                self.kernel_size
            ),
            np.uint8
        )

        opened = cv2.morphologyEx(
            binary,
            cv2.MORPH_OPEN,
            kernel
        )

        closed = cv2.morphologyEx(
            opened,
            cv2.MORPH_CLOSE,
            kernel
        )

        return closed

    # ======================================================
    # Contours
    # ======================================================

    def find_contours(
        self,
        binary
    ):
        """
        Detect contours.
        """

        contours, _ = cv2.findContours(
            binary,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        return contours

    # ======================================================
    # Draw Bounding Boxes
    # ======================================================

    def draw_bounding_boxes(
        self,
        image,
        contours
    ):
        """
        Draw bounding boxes.
        """

        output = image.copy()

        detected = 0

        for contour in contours:

            area = cv2.contourArea(
                contour
            )

            if area < self.min_area:
                continue

            x, y, w, h = cv2.boundingRect(
                contour
            )

            cv2.rectangle(
                output,
                (x, y),
                (x + w, y + h),
                (0, 0, 255),
                2
            )

            detected += 1

        return output, detected

    # ======================================================
    # Full Pipeline
    # ======================================================

    def detect(
        self,
        golden,
        aligned
    ):
        """
        Complete Difference Pipeline.
        """

        difference = self.compute_difference(
            golden,
            aligned
        )

        gray = self.to_grayscale(
            difference
        )

        binary = self.apply_threshold(
            gray
        )

        binary = self.morphology(
            binary
        )

        contours = self.find_contours(
            binary
        )

        output, detected = self.draw_bounding_boxes(
            aligned,
            contours
        )

        return {
            "difference": difference,
            "gray": gray,
            "binary": binary,
            "contours": contours,
            "output": output,
            "detected": detected
        }

    # ======================================================
    # Save
    # ======================================================

    @staticmethod
    def save(
        image,
        output_path
    ):
        """
        Save image.
        """

        output_path = Path(output_path)

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        success = cv2.imwrite(
            str(output_path),
            image
        )

        if not success:
            raise RuntimeError(
                f"Cannot save image : {output_path}"
            )