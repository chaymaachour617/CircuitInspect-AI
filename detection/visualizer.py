"""
Detection Visualizer

Draw AI detections on PCB images.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

from pathlib import Path

import cv2
import numpy as np

from detection.detection_result import (
    Detection,
    DetectionResult,
)


class DetectionVisualizer:
    """
    Visualize detection results.
    """

    def __init__(
        self,
        color: tuple[int, int, int] = (0, 255, 0),
        thickness: int = 2,
        font_scale: float = 0.6,
    ) -> None:

        self.color = color
        self.thickness = thickness
        self.font_scale = font_scale
            # ==========================================================
    # DRAW ONE DETECTION
    # ==========================================================

    def draw_detection(
        self,
        image: np.ndarray,
        detection: Detection,
    ) -> None:
        """
        Draw one detection.
        """

        x1, y1, x2, y2 = detection.bbox

        cv2.rectangle(

            image,

            (x1, y1),

            (x2, y2),

            self.color,

            self.thickness,

        )

        label = (

            f"{detection.class_name} "

            f"{detection.confidence:.2f}"

        )

        cv2.putText(

            image,

            label,

            (x1, max(20, y1 - 8)),

            cv2.FONT_HERSHEY_SIMPLEX,

            self.font_scale,

            self.color,

            self.thickness,

        )
            # ==========================================================
    # DRAW ALL
    # ==========================================================

    def draw(
        self,
        image: np.ndarray,
        result: DetectionResult,
    ) -> np.ndarray:
        """
        Draw all detections.
        """

        output = image.copy()

        for detection in result:

            self.draw_detection(

                output,

                detection,

            )

        return output
            # ==========================================================
    # SAVE
    # ==========================================================

    def save(
        self,
        image: np.ndarray,
        output_path: str | Path,
    ) -> None:
        """
        Save image.
        """

        output_path = Path(output_path)

        output_path.parent.mkdir(

            parents=True,

            exist_ok=True,

        )

        cv2.imwrite(

            str(output_path),

            image,

        )    # ==========================================================
    # SHOW
    # ==========================================================

    def show(
        self,
        image: np.ndarray,
        window_name: str = "Detection",
    ) -> None:
        """
        Display image.
        """

        cv2.imshow(

            window_name,

            image,

        )

        cv2.waitKey(0)

        cv2.destroyAllWindows()