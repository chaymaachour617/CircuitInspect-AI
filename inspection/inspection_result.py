"""
Inspection Result

Represents the complete PCB inspection result.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

import json

from dataclasses import (
    dataclass,
    field,
)

from typing import List

from geometry.geometry_result import GeometryResult
from detection.detection_result import DetectionResult
from barcode.barcode_result import BarcodeResult
from ocr.ocr_result import OCRResult

from inspection.defect import Defect
from inspection.enums import InspectionStatus


@dataclass(slots=True)
class InspectionResult:
    """
    Final result returned by the Inspection Engine.

    It aggregates every module of CircuitInspect AI.
    """

    # ==========================================================
    # GENERAL INFORMATION
    # ==========================================================

    pcb_id: str = ""

    image_name: str = ""

    status: InspectionStatus = InspectionStatus.PASSED

    processing_time: float = 0.0

    # ==========================================================
    # MODULE RESULTS
    # ==========================================================

    geometry_result: GeometryResult = field(
        default_factory=GeometryResult
    )

    detection_result: DetectionResult = field(
        default_factory=DetectionResult
    )

    barcode_result: BarcodeResult = field(
        default_factory=BarcodeResult
    )

    ocr_result: OCRResult = field(
        default_factory=OCRResult
    )

    # ==========================================================
    # DEFECTS
    # ==========================================================

    defects: List[Defect] = field(
        default_factory=list
    )

    # ==========================================================
    # WARNINGS / ERRORS
    # ==========================================================

    warnings: List[str] = field(
        default_factory=list
    )

    errors: List[str] = field(
        default_factory=list
    )

    # ==========================================================
    # VALIDATION
    # ==========================================================

    def __post_init__(self):

        if self.processing_time < 0:

            raise ValueError(
                "Processing time must be positive."
            )
        # ==========================================================
    # MODULE STATUS
    # ==========================================================

    @property
    def geometry_success(self) -> bool:

        return self.geometry_result.success


    @property
    def has_geometry(self) -> bool:

        return self.geometry_result is not None


    @property
    def has_detection(self) -> bool:

        return self.detection_result is not None


    @property
    def has_barcode(self) -> bool:

        return self.barcode_result is not None


    @property
    def has_ocr(self) -> bool:

        return self.ocr_result is not None


    @property
    def has_all_modules(self) -> bool:

        return (

            self.has_geometry

            and self.has_detection

            and self.has_barcode

            and self.has_ocr

        )
        # ==========================================================
    # COUNTERS
    # ==========================================================

    @property
    def defect_count(self) -> int:

        return len(self.defects)


    @property
    def barcode_count(self) -> int:

        return len(self.barcode_result)


    @property
    def text_count(self) -> int:

        return len(self.ocr_result)


    @property
    def detection_count(self) -> int:

        return len(self.detection_result)
        # ==========================================================
    # PROCESSING
    # ==========================================================

    @property
    def total_processing_time(self) -> float:

        return (

            self.geometry_result.processing_time

            + self.detection_result.inference_time

            + self.barcode_result.inference_time

            + self.ocr_result.inference_time

        )
        # ==========================================================
    # STATUS
    # ==========================================================

    @property
    def success(self) -> bool:

        return self.status == InspectionStatus.PASSED


    @property
    def has_defects(self) -> bool:

        return self.defect_count > 0


    @property
    def has_errors(self) -> bool:

        return len(self.errors) > 0


    @property
    def has_warnings(self) -> bool:

        return len(self.warnings) > 0
        # ==========================================================
    # SERIALIZATION
    # ==========================================================

    def to_dict(self) -> dict:
        """
        Convert inspection result to dictionary.
        """

        return {

            "pcb_id": self.pcb_id,

            "image_name": self.image_name,

            "status": self.status.value,

            "processing_time": self.processing_time,

            "geometry_result":
                self.geometry_result.to_dict(),

            "detection_result":
                self.detection_result.to_dict(),

            "barcode_result":
                self.barcode_result.to_dict(),

            "ocr_result":
                self.ocr_result.to_dict(),

            "defects": [

                defect.to_dict()

                for defect in self.defects

            ],

            "warnings":

                self.warnings,

            "errors":

                self.errors,

        }
    @classmethod
    def from_dict(
        cls,
        data: dict,
    ) -> "InspectionResult":
        """
        Create InspectionResult from dictionary.
        """

        result = cls(

            pcb_id=data.get(
                "pcb_id",
                "",
            ),

            image_name=data.get(
                "image_name",
                "",
            ),

            status=InspectionStatus(
                data.get(
                    "status",
                    InspectionStatus.PASSED.value,
                )
            ),

            processing_time=data.get(
                "processing_time",
                0.0,
            ),

            geometry_result=
                GeometryResult.from_dict(
                    data.get(
                        "geometry_result",
                        {},
                    )
                ),

            detection_result=
                DetectionResult.from_dict(
                    data.get(
                        "detection_result",
                        {},
                    )
                ),

            barcode_result=
                BarcodeResult.from_dict(
                    data.get(
                        "barcode_result",
                        {},
                    )
                ),

            ocr_result=
                OCRResult.from_dict(
                    data.get(
                        "ocr_result",
                        {},
                    )
                ),
        )

        result.defects = [

            Defect.from_dict(
                defect
            )

            for defect in data.get(
                "defects",
                [],
            )

        ]

        result.warnings = data.get(
            "warnings",
            [],
        )

        result.errors = data.get(
            "errors",
            [],
        )

        return result
    def to_json(
        self,
        indent: int = 4,
    ) -> str:
        """
        Convert to JSON.
        """

        return json.dumps(

            self.to_dict(),

            indent=indent,

        )
    @classmethod
    def from_json(
        cls,
        json_string: str,
    ) -> "InspectionResult":
        """
        Create InspectionResult from JSON.
        """

        return cls.from_dict(

            json.loads(
                json_string
            )

        )
        # ==========================================================
    # SUMMARY
    # ==========================================================

    def summary(self) -> None:
        """
        Display inspection summary.
        """

        print("=" * 70)
        print("INSPECTION RESULT")
        print("=" * 70)

        print(f"PCB ID              : {self.pcb_id}")
        print(f"Image               : {self.image_name}")
        print(f"Status              : {self.status.value}")

        print()

        print("MODULES")
        print("-" * 70)

        print(
            f"Geometry            : "
            f"{'OK' if self.geometry_success else 'FAILED'}"
        )

        print(
            f"Detection           : "
            f"{self.detection_count} detections"
        )

        print(
            f"OCR                 : "
            f"{self.text_count} texts"
        )

        print(
            f"Barcode             : "
            f"{self.barcode_count} barcodes"
        )

        print()

        print("DEFECTS")
        print("-" * 70)

        print(f"Detected defects    : {self.defect_count}")

        if self.has_defects:

            for defect in self.defects:

                print(

                    f" - {defect.name}"

                    f" ({defect.severity.value})"

                )

        print()

        print("WARNINGS")
        print("-" * 70)

        if self.has_warnings:

            for warning in self.warnings:

                print(f" - {warning}")

        else:

            print("None")

        print()

        print("ERRORS")
        print("-" * 70)

        if self.has_errors:

            for error in self.errors:

                print(f" - {error}")

        else:

            print("None")

        print()

        print("TIMING")
        print("-" * 70)

        print(

            f"Geometry            : "

            f"{self.geometry_result.processing_time:.3f} s"

        )

        print(

            f"Detection           : "

            f"{self.detection_result.inference_time:.3f} s"

        )

        print(

            f"OCR                 : "

            f"{self.ocr_result.inference_time:.3f} s"

        )

        print(

            f"Barcode             : "

            f"{self.barcode_result.inference_time:.3f} s"

        )

        print("-" * 70)

        print(

            f"Total               : "

            f"{self.total_processing_time:.3f} s"

        )

        print("=" * 70)
        # ==========================================================
    # STRING
    # ==========================================================

    def __str__(self) -> str:

        return (

            "InspectionResult("

            f"status={self.status.value}, "

            f"geometry={self.geometry_success}, "

            f"defects={self.defect_count}, "

            f"texts={self.text_count}, "

            f"barcodes={self.barcode_count}, "

            f"time={self.total_processing_time:.3f}s"

            ")"

        )
    