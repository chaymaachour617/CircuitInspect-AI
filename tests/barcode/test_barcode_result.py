"""
Barcode Result Test

Unit test for Barcode and BarcodeResult.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from barcode.barcode_result import (
    Barcode,
    BarcodeResult,
)


def main() -> None:

    print("=" * 60)
    print("BARCODE RESULT TEST")
    print("=" * 60)

    # ======================================================
    # Create barcodes
    # ======================================================

    barcode1 = Barcode(
        barcode_type="QR Code",
        value="PCB-STM32-001",
        confidence=0.98,
        bbox=(100, 120, 80, 80),
    )

    barcode2 = Barcode(
        barcode_type="DataMatrix",
        value="SN-458796",
        confidence=0.94,
        bbox=(250, 150, 70, 70),
    )

    # ======================================================
    # Create result
    # ======================================================

    result = BarcodeResult()

    result.image_width = 640
    result.image_height = 480
    result.inference_time = 0.018

    result.add_barcode(barcode1)
    result.add_barcode(barcode2)

    # ======================================================
    # Information
    # ======================================================

    print(f"Barcodes            : {result.count}")
    print(f"Has barcodes        : {result.has_barcodes}")
    print(f"Average confidence  : {result.average_confidence:.3f}")

    print()

    print("Image size")
    print(f"{result.image_width} x {result.image_height}")

    # ======================================================
    # Serialization
    # ======================================================

    data = result.to_dict()

    print()
    print("Dictionary : OK")

    restored = BarcodeResult.from_dict(data)

    print("From Dictionary : OK")

    # ======================================================
    # JSON
    # ======================================================

    print()

    print("JSON")
    print("-" * 60)

    print(restored.to_json())

    print("-" * 60)

    # ======================================================
    # Iterator
    # ======================================================

    print()

    print("Iterating barcodes")
    print("-" * 60)

    for barcode in restored:

        print(
            f"{barcode.barcode_type:<15}"
            f"{barcode.value:<20}"
            f"{barcode.confidence:.2f}"
        )

    print("-" * 60)

    print()

    print("=" * 60)
    print("Test completed successfully.")
    print("=" * 60)


if __name__ == "__main__":

    main()