"""
Barcode Detector Test

Unit test for BarcodeDetector.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path

import cv2

from barcode.barcode_detector import BarcodeDetector


def main() -> None:

    print("=" * 70)
    print("BARCODE DETECTOR TEST")
    print("=" * 70)

    # ======================================================
    # Image
    # ======================================================

    image_path = Path(
        "tests/assets/qr_test.png"
    )

    assert image_path.exists(), (
        f"Image not found: {image_path}"
    )

    image = cv2.imread(
        str(image_path)
    )

    assert image is not None, (
        "Unable to load image."
    )

    print("Image loaded successfully.")

    # ======================================================
    # Detector
    # ======================================================

    detector = BarcodeDetector()

    detector.summary()

    # ======================================================
    # Detection
    # ======================================================

    result = detector.detect(
        image
    )

    print()

    print("=" * 70)
    print("RESULTS")
    print("=" * 70)

    print(
        f"Detected Barcodes : {result.count}"
    )

    print(
        f"Inference Time    : "
        f"{result.inference_time:.4f} s"
    )

    print()

    if result:

        for barcode in result:

            print(
                f"Type       : {barcode.barcode_type}"
            )

            print(
                f"Value      : {barcode.value}"
            )

            print(
                f"Confidence : "
                f"{barcode.confidence:.2f}"
            )

            print(
                f"BBox       : "
                f"{barcode.bbox}"
            )

            print("-" * 50)

    else:

        print("No barcode detected.")

    # ======================================================
    # Validation
    # ======================================================

    assert result.count == 1, (
        "Exactly one QR Code was expected."
    )

    print()

    print("=" * 70)
    print("Test completed successfully.")
    print("=" * 70)


if __name__ == "__main__":

    main()