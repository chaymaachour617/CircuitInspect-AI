"""
Inspection Enums

Common enumerations used across the
CircuitInspect AI inspection module.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from enum import Enum


class DefectCategory(str, Enum):
    """
    Defect categories.
    """

    COMPONENT = "Component"
    ASSEMBLY = "Assembly"
    GEOMETRY = "Geometry"
    OCR = "OCR"
    BARCODE = "Barcode"
    OTHER = "Other"


class DefectSeverity(str, Enum):
    """
    Defect severity levels.
    """

    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


class DetectionSource(str, Enum):
    """
    Source that detected the defect.
    """

    GEOMETRY = "Geometry"
    YOLO = "YOLO"
    OCR = "OCR"
    BARCODE = "Barcode"
    MANUAL = "Manual"
    UNKNOWN = "Unknown"


class InspectionStatus(str, Enum):
    """
    Final PCB inspection status.
    """

    PASSED = "Passed"
    FAILED = "Failed"
    WARNING = "Warning"