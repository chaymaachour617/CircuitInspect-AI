"""
Test Inspection Result Entity

Author : Chayma Achour
Project : CircuitInspect AI
"""

from inspection.defect import Defect
from inspection.inspection_result import InspectionResult

from inspection.enums import (
    DefectCategory,
    DefectSeverity,
    DetectionSource,
    InspectionStatus
)


def main():

    print("=" * 70)
    print("Inspection Result Test")
    print("=" * 70)

    # -----------------------------------------------------
    # Create defects
    # -----------------------------------------------------

    defect1 = Defect(

        id=1,

        name="Missing Component",

        category=DefectCategory.COMPONENT,

        severity=DefectSeverity.CRITICAL,

        confidence=0.98,

        bbox=(100, 60, 40, 30),

        source=DetectionSource.YOLO,

        description="Capacitor C15 is missing.",

        recommendation="Replace capacitor."
    )

    defect2 = Defect(

        id=2,

        name="Misalignment",

        category=DefectCategory.GEOMETRY,

        severity=DefectSeverity.MEDIUM,

        confidence=0.91,

        bbox=(220, 110, 50, 35),

        source=DetectionSource.GEOMETRY,

        description="Component shifted.",

        recommendation="Realign component."
    )

    # -----------------------------------------------------
    # Create inspection result
    # -----------------------------------------------------

    result = InspectionResult(

        pcb_code="PCB-001",

        model="STM32",

        version="V2",

        inspection_time=0.84,

        status=InspectionStatus.FAILED,

        quality_score=94.6,

        geometry_success=True,

        barcode="PCB000001",

        ocr_text="STM32F407"
    )

    result.add_defect(defect1)
    result.add_defect(defect2)

    # -----------------------------------------------------
    # Display
    # -----------------------------------------------------

    print("\nInspection Object")
    print("-" * 70)
    print(result)

    print("\nSummary")
    print("-" * 70)
    print(result.summary())

    print("\nStatistics")
    print("-" * 70)

    print(f"Defect count     : {result.defect_count}")
    print(f"Critical defects : {result.critical_count}")
    print(f"Passed           : {result.passed}")

    print("\nDictionary")
    print("-" * 70)

    dictionary = result.to_dict()

    print(dictionary)

    print("\nJSON")
    print("-" * 70)

    print(result.to_json())

    print("\nReconstruction")
    print("-" * 70)

    new_result = InspectionResult.from_dict(
        dictionary
    )

    print(new_result)

    print(new_result.summary())

    # -----------------------------------------------------
    # Validation
    # -----------------------------------------------------

    assert new_result.pcb_code == result.pcb_code

    assert new_result.model == result.model

    assert new_result.version == result.version

    assert new_result.status == result.status

    assert new_result.defect_count == 2

    assert new_result.critical_count == 1

    assert new_result.barcode == result.barcode

    assert new_result.ocr_text == result.ocr_text

    print("\nAll tests passed successfully!")

    print("=" * 70)


if __name__ == "__main__":

    main()