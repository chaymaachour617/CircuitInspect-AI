"""
YOLO Detector Test

Integration test for YOLODetector.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path

import cv2

from detection.yolo_detector import YOLODetector


def main():

    print()

    print("=" * 60)
    print("YOLO DETECTOR TEST")
    print("=" * 60)

    # ======================================================
    # Configuration
    # ======================================================

    model_path = Path(
        "models/best.pt"
    )

    PROJECT_ROOT = Path(__file__).resolve().parents[2]

    image_path = PROJECT_ROOT / "tests" / "assets" / "test_pcb.jpg"

    # ------------------------------------------------------

    assert model_path.exists(), (
        f"Model not found: {model_path}"
    )

    assert image_path.exists(), (
        f"Image not found: {image_path}"
    )

    # ======================================================
    # Load image
    # ======================================================

    image = cv2.imread(
        str(image_path)
    )

    assert image is not None

    print()

    print("Image loaded      : OK")

    # ======================================================
    # Detector
    # ======================================================

    detector = YOLODetector(

        model_path=model_path,

        confidence_threshold=0.5,

        device="cpu",

    )

    detector.summary()

    # ======================================================
    # Detection
    # ======================================================

    result = detector.detect(
        image
    )

    # ======================================================
    # Assertions
    # ======================================================

    assert result is not None

    assert result.image_width == image.shape[1]

    assert result.image_height == image.shape[0]

    assert result.inference_time >= 0

    print()

    print("Number of detections :", result.count)

    print(
        "Average confidence  :",
        round(
            result.average_confidence,
            3,
        ),
    )

    print()

    for detection in result:

        print("-" * 60)

        print("Class      :", detection.class_name)

        print("Confidence :", round(
            detection.confidence,
            3,
        ))

        print("BBox       :", detection.bbox)

    print("-" * 60)

    print()

    print("=" * 60)

    print("Integration test completed successfully.")

    print("=" * 60)


if __name__ == "__main__":

    main()