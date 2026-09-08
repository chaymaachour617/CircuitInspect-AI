"""
Inspection Engine Test

Author : Chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path

import cv2

from services.geometry_service import GeometryService
from services.detection_service import DetectionService
from services.ocr_service import OCRService
from services.barcode_service import BarcodeService

from inspection.inspection_engine import InspectionEngine


def main():

    print("=" * 70)
    print("INSPECTION ENGINE TEST")
    print("=" * 70)

    # --------------------------------------------------
    # Services
    # --------------------------------------------------

    geometry_service = GeometryService()

    detection_service = DetectionService(
        model_path="models/best.pt"
    )

    ocr_service = OCRService()

    barcode_service = BarcodeService()

    # --------------------------------------------------
    # Engine
    # --------------------------------------------------

    engine = InspectionEngine(

        geometry_service=geometry_service,

        detection_service=detection_service,

        barcode_service=barcode_service,

        ocr_service=ocr_service,

    )

    # --------------------------------------------------
    # Images
    # --------------------------------------------------

    golden_path = Path(
    "tests/assets/golden_pcb.jpg"
    )

    image_path = Path(
    "tests/assets/test_pcb.jpg"
    )

    golden = cv2.imread(
        str(golden_path)
    )

    image = cv2.imread(
        str(image_path)
    )

    if golden is None:

        raise FileNotFoundError(

            f"Golden image not found : {golden_path}"

        )

    if image is None:

        raise FileNotFoundError(

            f"Test image not found : {image_path}"

        )

    print("Images loaded successfully.")

    # --------------------------------------------------
    # Inspection
    # --------------------------------------------------

    result = engine.inspect(

        image=image,

        golden_image=golden,

        pcb_id="PCB-STM32-REV3",

        image_name=image_path.name,

    )

    print()

    result.summary()

    print()

    print("=" * 70)
    print("INSPECTION ENGINE TEST PASSED")
    print("=" * 70)


if __name__ == "__main__":

    main()