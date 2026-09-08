"""
Test Defect Entity

Author : Chayma Achour
Project : CircuitInspect AI
"""

from inspection.defect import Defect
from inspection.enums import (
    DefectCategory,
    DefectSeverity,
    DetectionSource,
)


def main():

    print("=" * 60)
    print("Defect Entity Test")
    print("=" * 60)

    defect = Defect(

        id=1,

        name="Missing Component",

        category=DefectCategory.COMPONENT,

        severity=DefectSeverity.CRITICAL,

        confidence=0.98,

        bbox=(120, 60, 40, 30),

        source=DetectionSource.YOLO,

        description="Capacitor C15 is missing.",

        recommendation="Replace the capacitor."
    )

    print("\nDefect Object")
    print("-" * 60)
    print(defect)

    print("\nProperties")
    print("-" * 60)

    print(f"ID            : {defect.id}")
    print(f"Name          : {defect.name}")
    print(f"Category      : {defect.category.value}")
    print(f"Severity      : {defect.severity.value}")
    print(f"Confidence    : {defect.confidence:.2f}")
    print(f"BBox          : {defect.bbox}")
    print(f"Source        : {defect.source.value}")
    print(f"Area          : {defect.area}")
    print(f"Center        : {defect.center}")

    print("\nDictionary")
    print("-" * 60)
    print(defect.to_dict())

    print("\nJSON")
    print("-" * 60)
    print(defect.to_json())

    print("\nReconstruction from Dictionary")
    print("-" * 60)

    defect2 = Defect.from_dict(
        defect.to_dict()
    )

    print(defect2)

    print("\nValidation")

    assert defect.id == defect2.id
    assert defect.name == defect2.name
    assert defect.category == defect2.category
    assert defect.severity == defect2.severity
    assert defect.confidence == defect2.confidence
    assert defect.bbox == defect2.bbox
    assert defect.source == defect2.source

    print("All tests passed successfully!")

    print("=" * 60)


if __name__ == "__main__":
    main()