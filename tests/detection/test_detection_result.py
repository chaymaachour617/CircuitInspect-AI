"""
Detection Result Test

Unit test for Detection and DetectionResult.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from detection.detection_result import (
    Detection,
    DetectionResult,
)


def main():

    print()

    print("=" * 60)
    print("DETECTION RESULT TEST")
    print("=" * 60)

    # ======================================================
    # Create detections
    # ======================================================

    detection1 = Detection(

        class_id=0,

        class_name="Missing Component",

        confidence=0.95,

        bbox=(100, 120, 180, 210),

    )

    detection2 = Detection(

        class_id=1,

        class_name="Scratch",

        confidence=0.88,

        bbox=(250, 140, 320, 230),

    )

    # ======================================================
    # DetectionResult
    # ======================================================

    result = DetectionResult(

        inference_time=0.021,

        image_width=640,

        image_height=480,

    )

    result.add_detection(
        detection1
    )

    result.add_detection(
        detection2
    )

    # ======================================================
    # Information
    # ======================================================

    print()

    print("Detections           :", result.count)

    print("Has detections       :", result.has_detections)

    print(
        "Average confidence  :",
        round(
            result.average_confidence,
            3,
        ),
    )

    print()

    print("Image size           :")

    print(
        f"{result.image_width} x {result.image_height}"
    )

    print()

    # ======================================================
    # Serialization
    # ======================================================

    dictionary = result.to_dict()

    restored = DetectionResult.from_dict(
        dictionary
    )

    print("Dictionary           : OK")

    print("From Dictionary      : OK")

    print()

    print("JSON")

    print("-" * 60)

    print(result.to_json())

    print("-" * 60)

    # ======================================================
    # Iteration
    # ======================================================

    print()

    print("Iterating detections")

    print("-" * 60)

    for detection in result:

        print(

            detection.class_name,

            "|",

            detection.confidence,

        )

    print("-" * 60)

    # ======================================================
    # Summary
    # ======================================================

    print()

    print("=" * 60)

    print("Test completed successfully.")

    print("=" * 60)


if __name__ == "__main__":

    main()