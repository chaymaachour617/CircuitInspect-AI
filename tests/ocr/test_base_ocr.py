"""
Test Base OCR

Author : Chayma Achour
Project : CircuitInspect AI
"""

from ocr.base_ocr import BaseOCR
from ocr.ocr_result import (
    OCRResult,
    OCRText,
)


class FakeOCR(BaseOCR):
    """
    Fake OCR engine used for testing.
    """

    def load_engine(self):

        self.engine = "Fake PaddleOCR"

    def read(self, image):

        result = OCRResult()

        result.add_text(

            OCRText(

                text="STM32F407",

                confidence=0.99,

                bbox=(100, 60, 120, 35)

            )

        )

        return result


def main():

    print("=" * 70)
    print("Base OCR Test")
    print("=" * 70)

    ocr = FakeOCR(

        language="en",

        use_gpu=False

    )

    print("\nOCR Engine")
    print("-" * 70)

    print(ocr)

    print("\nInitial State")
    print("-" * 70)

    print(f"Loaded     : {ocr.is_loaded}")
    print(f"Language   : {ocr.get_language()}")
    print(f"GPU        : {ocr.use_gpu}")

    print("\nLoading Engine")
    print("-" * 70)

    ocr.load_engine()

    print(f"Loaded     : {ocr.is_loaded}")

    print("\nChanging Language")
    print("-" * 70)

    ocr.set_language("fr")

    print(f"Language   : {ocr.get_language()}")

    print("\nEnable GPU")
    print("-" * 70)

    ocr.enable_gpu()

    print(f"GPU        : {ocr.use_gpu}")

    print("\nReading Image")
    print("-" * 70)

    result = ocr.read(None)

    print(result)

    print()

    for text in result.texts:

        print(f"Text       : {text.text}")
        print(f"Confidence : {text.confidence:.2f}")
        print(f"BBox       : {text.bbox}")
        print()

    print("\nSummary")
    print("-" * 70)

    ocr.summary()

    print("\nAssertions")
    print("-" * 70)

    assert ocr.is_loaded

    assert ocr.get_language() == "fr"

    assert ocr.use_gpu

    assert result.count == 1

    assert result.texts[0].text == "STM32F407"

    print("All tests passed successfully!")

    print("=" * 70)


if __name__ == "__main__":

    main()