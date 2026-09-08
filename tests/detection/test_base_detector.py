"""
Test Base Detector

Author : Chayma Achour
Project : CircuitInspect AI
"""

from detection.base_detector import BaseDetector
from inspection.defect import Defect
from inspection.enums import (
    DefectCategory,
    DefectSeverity,
    DetectionSource,
)


class FakeDetector(BaseDetector):
    """
    Fake detector used for testing.
    """

    def load_model(self):

        self.model = "Fake YOLO Model"

    def detect(self, image):

        return [

            Defect(

                id=1,

                name="Missing Component",

                category=DefectCategory.COMPONENT,

                severity=DefectSeverity.CRITICAL,

                confidence=0.98,

                bbox=(100, 60, 40, 30),

                source=DetectionSource.YOLO,

                description="Component missing.",

                recommendation="Replace component."

            )

        ]


def main():

    print("=" * 70)
    print("Base Detector Test")
    print("=" * 70)

    detector = FakeDetector(

        model_path="models/yolo.pt",

        confidence_threshold=0.5

    )

    print("\nDetector")
    print("-" * 70)

    print(detector)

    print("\nInitial State")
    print("-" * 70)

    print(f"Loaded      : {detector.is_loaded}")
    print(f"Confidence  : {detector.get_confidence()}")

    print("\nLoading Model")
    print("-" * 70)

    detector.load_model()

    print(f"Loaded      : {detector.is_loaded}")

    print("\nUpdating Confidence")
    print("-" * 70)

    detector.set_confidence(0.75)

    print(detector.get_confidence())

    print("\nRunning Detection")
    print("-" * 70)

    detections = detector.detect(None)

    print(f"Detections : {len(detections)}")

    for defect in detections:

        print(defect)

    print("\nSummary")
    print("-" * 70)

    detector.summary()

    print("\nAssertions")
    print("-" * 70)

    assert detector.is_loaded

    assert detector.get_confidence() == 0.75

    assert len(detections) == 1

    assert detections[0].name == "Missing Component"

    print("All tests passed successfully!")

    print("=" * 70)


if __name__ == "__main__":

    main()