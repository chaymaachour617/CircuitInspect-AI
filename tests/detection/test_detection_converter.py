"""
Detection Converter Test

Unit test for DetectionConverter.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from detection.detection_converter import DetectionConverter
from detection.detection_result import (
    Detection,
    DetectionResult,
)

from inspection.enums import (
    DefectCategory,
    DefectSeverity,
)


def main():

    print()

    print("=" * 60)
    print("DETECTION CONVERTER TEST")
    print("=" * 60)

    # ======================================================
    # Create DetectionResult
    # ======================================================

    result = DetectionResult()

    result.add_detection(

        Detection(

            class_id=0,

            class_name="Missing Component",

            confidence=0.96,

            bbox=(100, 120, 180, 220),

        )

    )

    result.add_detection(

        Detection(

            class_id=1,

            class_name="Scratch",

            confidence=0.91,

            bbox=(250, 160, 330, 260),

        )

    )

    # ======================================================
    # Create Converter
    # ======================================================

    converter = DetectionConverter(

        category_mapping={

            "Missing Component":
                DefectCategory.COMPONENT,

            "Scratch":
                DefectCategory.OTHER,

        },

        severity_mapping={

            "Missing Component":
                DefectSeverity.HIGH,

            "Scratch":
                DefectSeverity.LOW,

        },

    )

    # ======================================================
    # Convert
    # ======================================================

    defects = converter.convert(result)

    # ======================================================
    # Results
    # ======================================================

    print()

    print("Number of defects :", len(defects))

    print()

    for defect in defects:

        print("-" * 60)

        print(f"ID             : {defect.id}")

        print(f"Name           : {defect.name}")

        print(f"Category       : {defect.category.value}")

        print(f"Severity       : {defect.severity.value}")

        print(f"Confidence     : {defect.confidence:.2f}")

        print(f"Source         : {defect.source.value}")

        print(f"BBox           : {defect.bbox}")

        print(f"Description    : {defect.description}")

        print(f"Recommendation : {defect.recommendation}")

    print("-" * 60)

    print()

    print("=" * 60)

    print("Test completed successfully.")

    print("=" * 60)


if __name__ == "__main__":

    main()