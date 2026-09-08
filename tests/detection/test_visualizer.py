"""
Detection Visualizer Test

Unit test for DetectionVisualizer.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path

import cv2
import numpy as np

from detection.detection_result import (
    Detection,
    DetectionResult,
)
from detection.visualizer import DetectionVisualizer


def main():

    print()

    print("=" * 60)
    print("DETECTION VISUALIZER TEST")
    print("=" * 60)

    # ======================================================
    # Create Test Image
    # ======================================================

    image = np.zeros(
        (480, 640, 3),
        dtype=np.uint8,
    )

    print()

    print("Test image created : OK")

    # ======================================================
    # Create DetectionResult
    # ======================================================

    result = DetectionResult()

    result.add_detection(

        Detection(

            class_id=0,

            class_name="Missing Component",

            confidence=0.96,

            bbox=(100, 120, 220, 250),

        )

    )

    result.add_detection(

        Detection(

            class_id=1,

            class_name="Scratch",

            confidence=0.91,

            bbox=(300, 180, 420, 280),

        )

    )

    print("DetectionResult    : OK")

    # ======================================================
    # Visualizer
    # ======================================================

    visualizer = DetectionVisualizer()

    annotated = visualizer.draw(
        image,
        result,
    )

    print("Drawing            : OK")

    # ======================================================
    # Save
    # ======================================================

    output_path = Path(
        "tests/detection/annotated_test.jpg"
    )

    visualizer.save(
        annotated,
        output_path,
    )

    print(
        f"Image saved        : {output_path.exists()}"
    )

    # ======================================================
    # Reload
    # ======================================================

    loaded = cv2.imread(
        str(output_path)
    )

    print(
        f"Image loaded       : {loaded is not None}"
    )

    # ======================================================
    # Cleanup
    # ======================================================

    if output_path.exists():

        output_path.unlink()

        print("Temporary image    : Deleted")

    print()

    print("=" * 60)
    print("Test completed successfully.")
    print("=" * 60)


if __name__ == "__main__":

    main()