"""
Detection Service Test

Integration test for the DetectionService.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path

import cv2

from services import DetectionService


def main():

    print("=" * 70)
    print("DETECTION SERVICE TEST")
    print("=" * 70)

    # ------------------------------------------------------
    # Paths
    # ------------------------------------------------------

    model_path = Path("models/best.pt")

    image_path = Path(
        "tests/assets/pcb_test.jpg"
    )

    # ------------------------------------------------------
    # Check files
    # ------------------------------------------------------

    assert model_path.exists(), (
        f"Model not found: {model_path}"
    )

    assert image_path.exists(), (
        f"Image not found: {image_path}"
    )

    # ------------------------------------------------------
    # Load image
    # ------------------------------------------------------

    image = cv2.imread(str(image_path))

    assert image is not None, (
        "Unable to load image."
    )

    print("Image loaded successfully.")

    # ------------------------------------------------------
    # Load detector
    # ------------------------------------------------------

    service = DetectionService(
        model_path=model_path
    )

    print("Model loaded successfully.")

    # ------------------------------------------------------
    # Detection
    # ------------------------------------------------------

    result = service.detect(image)

    # ------------------------------------------------------
    # Results
    # ------------------------------------------------------

    print()

    print("=" * 70)
    print("RESULTS")
    print("=" * 70)

    print(
        f"Detections : {result.count}"
    )

    print(
        f"Inference : "
        f"{result.inference_time:.3f} s"
    )

    print()

    for detection in result:

        print(
            f"{detection.class_name:<20}"
            f"{detection.confidence:.3f}"
        )

    print()

    print("=" * 70)
    print("Test completed successfully.")
    print("=" * 70)


if __name__ == "__main__":

    main()