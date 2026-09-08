"""
Test OCR Converter

Author : Chayma Achour
Project : CircuitInspect AI
"""

from ocr.ocr_result import (
    OCRText,
    OCRResult,
)

from ocr.ocr_converter import (
    OCRConverter,
)


def main():

    print("=" * 70)
    print("OCR Converter Test")
    print("=" * 70)

    result = OCRResult()

    result.add_text(

        OCRText(

            text="STM32F407",

            confidence=0.99,

            bbox=(100, 60, 120, 35)

        )

    )

    result.add_text(

        OCRText(

            text="C15",

            confidence=0.98,

            bbox=(250, 120, 40, 25)

        )

    )

    result.add_text(

        OCRText(

            text="R32",

            confidence=0.97,

            bbox=(310, 120, 40, 25)

        )

    )

    result.add_text(

        OCRText(

            text="REV 2.0",

            confidence=0.95,

            bbox=(150, 200, 90, 30)

        )

    )

    result.add_text(

        OCRText(

            text="SN458796",

            confidence=0.96,

            bbox=(200, 250, 120, 30)

        )

    )

    converter = OCRConverter()

    data = converter.convert(result)

    print()

    print("All Texts")
    print("-" * 70)

    print(data["texts"])

    print()

    print("Components")
    print("-" * 70)

    print(data["components"])

    print()

    print("Serial Numbers")
    print("-" * 70)

    print(data["serial_numbers"])

    print()

    print("Revisions")
    print("-" * 70)

    print(data["revisions"])

    print()

    print("Assertions")
    print("-" * 70)

    assert len(data["texts"]) == 5

    assert len(data["components"]) == 2

    assert len(data["serial_numbers"]) == 1

    assert len(data["revisions"]) == 1

    assert "STM32F407" in data["texts"]

    assert "C15" in data["components"]

    assert "R32" in data["components"]

    assert "SN458796" in data["serial_numbers"]

    assert "REV 2.0" in data["revisions"]

    print("All tests passed successfully!")

    print("=" * 70)


if __name__ == "__main__":

    main()