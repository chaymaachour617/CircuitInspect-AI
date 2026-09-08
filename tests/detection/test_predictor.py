"""
Predictor Test

Unit test for Predictor.

Author : Chayma Achour
Project : CircuitInspect AI
"""

import numpy as np

from detection.base_detector import BaseDetector
from detection.detection_result import (
    Detection,
    DetectionResult,
)
from detection.predictor import Predictor


class FakeDetector(BaseDetector):
    """
    Fake detector used for unit testing.
    """

    def load_model(self):

        self.model = True

    def detect(
        self,
        image,
        classes=None,
    ) -> DetectionResult:

        result = DetectionResult(

            inference_time=0.015,

            image_width=image.shape[1],

            image_height=image.shape[0],

        )

        result.add_detection(

            Detection(

                class_id=0,

                class_name="Missing Component",

                confidence=0.98,

                bbox=(100, 100, 220, 220),

            )

        )

        return result


def main():

    print()

    print("=" * 60)

    print("PREDICTOR TEST")

    print("=" * 60)

    image = np.zeros(

        (480, 640, 3),

        dtype=np.uint8,

    )

    detector = FakeDetector()

    predictor = Predictor(

        detector

    )

    result = predictor.predict(

        image

    )

    # ======================================================
    # Assertions
    # ======================================================

    assert result is not None

    assert result.has_detections

    assert result.count == 1

    assert result.image_width == 640

    assert result.image_height == 480

    assert result.detections[0].class_name == "Missing Component"

    print()

    print("Detection count :", result.count)

    print("Prediction      : OK")

    print()

    print("=" * 60)

    print("Test completed successfully.")

    print("=" * 60)


if __name__ == "__main__":

    main()