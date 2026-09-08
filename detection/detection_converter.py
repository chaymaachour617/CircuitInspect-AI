"""
Detection Converter

Convert DetectionResult objects into Defect objects.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

from typing import Dict, List

from detection.detection_result import DetectionResult
from inspection.defect import Defect
from inspection.enums import (
    DefectCategory,
    DefectSeverity,
    DetectionSource,
)


class DetectionConverter:
    """
    Convert AI detections into business Defect entities.
    """

    def __init__(
        self,
        category_mapping: Dict[str, DefectCategory] | None = None,
        severity_mapping: Dict[str, DefectSeverity] | None = None,
    ):

        self.category_mapping = category_mapping or {}

        self.severity_mapping = severity_mapping or {}

    # --------------------------------------------------
    # Public API
    # --------------------------------------------------

    def convert(
        self,
        detection_result: DetectionResult,
    ) -> List[Defect]:
        """
        Convert DetectionResult into a list of Defect objects.
        """

        defects: List[Defect] = []

        for index, detection in enumerate(
            detection_result.detections,
            start=1,
        ):

            category = self.category_mapping.get(
                detection.class_name,
                DefectCategory.COMPONENT,
            )

            severity = self.severity_mapping.get(
                detection.class_name,
                DefectSeverity.MEDIUM,
            )

            defect = Defect(

                id=index,

                name=detection.class_name,

                category=category,

                severity=severity,

                confidence=detection.confidence,

                bbox=detection.bbox,

                source=DetectionSource.YOLO,

                description=f"{detection.class_name} detected.",

                recommendation=self._recommendation(
                    detection.class_name
                ),
            )

            defects.append(defect)

        return defects

    # --------------------------------------------------
    # Recommendation Generator
    # --------------------------------------------------

    def _recommendation(
        self,
        defect_name: str,
    ) -> str:
        """
        Return a recommendation according to
        defect type.
        """

        recommendations = {

            "Missing Component":
                "Replace the missing component.",

            "Wrong Component":
                "Verify the installed component.",

            "Misalignment":
                "Realign the component.",

            "Damage":
                "Replace the damaged component.",

            "Bent Pin":
                "Inspect and straighten or replace the connector.",

            "Foreign Object":
                "Remove the foreign object from the PCB.",

        }

        return recommendations.get(

            defect_name,

            "Manual inspection recommended.",

        )