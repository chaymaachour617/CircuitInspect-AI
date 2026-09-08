"""
Test OCR Result

Author : Chayma Achour
Project : CircuitInspect AI
"""

from ocr.ocr_result import (
    OCRText,
    OCRResult,
)


def main():

    print("=" * 70)
    print("OCR Result Test")
    print("=" * 70)

    # --------------------------------------------------
    # Create OCR texts
    # --------------------------------------------------

    text1 = OCRText(

        text="STM32F407",

        confidence=0.99,

        bbox=(100, 60, 120, 35),

    )

    text2 = OCRText(

        text="REV 2.0",

        confidence=0.96,

        bbox=(250, 150, 90, 30),

    )

    # --------------------------------------------------
    # Create OCR Result
    # --------------------------------------------------

    result = OCRResult(

        inference_time=0.031,

        image_width=640,

        image_height=480,

    )

    result.add_text(text1)

    result.add_text(text2)

    # --------------------------------------------------
    # Display
    # --------------------------------------------------

    print("\nOCR Result")
    print("-" * 70)

    print(result)

    print("\nRecognized Texts")
    print("-" * 70)

    for text in result.texts:

        print(f"Text        : {text.text}")
        print(f"Confidence  : {text.confidence:.2f}")
        print(f"BBox        : {text.bbox}")
        print(f"Area        : {text.area}")
        print(f"Center      : {text.center}")
        print()

    print("Statistics")
    print("-" * 70)

    print(f"Text Count      : {result.count}")
    print(f"Inference Time  : {result.inference_time:.3f} s")
    print(f"Image Size      : {result.image_width} x {result.image_height}")

    # --------------------------------------------------
    # Dictionary
    # --------------------------------------------------

    print("\nDictionary")
    print("-" * 70)

    dictionary = result.to_dict()

    print(dictionary)

    # --------------------------------------------------
    # JSON
    # --------------------------------------------------

    print("\nJSON")
    print("-" * 70)

    print(result.to_json())

    # --------------------------------------------------
    # Reconstruction
    # --------------------------------------------------

    print("\nReconstruction")
    print("-" * 70)

    new_result = OCRResult.from_dict(
        dictionary
    )

    print(new_result)

    # --------------------------------------------------
    # Assertions
    # --------------------------------------------------

    assert new_result.count == 2

    assert new_result.image_width == 640

    assert new_result.image_height == 480

    assert abs(new_result.inference_time - 0.031) < 1e-9

    assert new_result.texts[0].text == "STM32F407"

    assert new_result.texts[1].text == "REV 2.0"

    assert new_result.texts[0].area == 4200

    assert new_result.texts[1].area == 2700

    print()

    print("All tests passed successfully!")

    print("=" * 70)


if __name__ == "__main__":

    main()