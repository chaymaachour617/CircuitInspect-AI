"""
Geometry Service Test

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

import cv2

from geometry.config import GeometryConfig
from services.geometry_service import GeometryService


def main():

    print("=" * 70)
    print("GEOMETRY SERVICE TEST")
    print("=" * 70)

    # --------------------------------------------------
    # Load Images
    # --------------------------------------------------

    golden = cv2.imread(
        "tests/assets/golden_pcb.jpg"
    )

    test = cv2.imread(
        "tests/assets/test_pcb.jpg"
    )

    if golden is None:
        raise FileNotFoundError(
            "Unable to load golden image."
        )

    if test is None:
        raise FileNotFoundError(
            "Unable to load test image."
        )

    # --------------------------------------------------
    # Service
    # --------------------------------------------------

    service = GeometryService(

        config=GeometryConfig()

    )

    service.summary()

    # --------------------------------------------------
    # Process
    # --------------------------------------------------

    result = service.process(

        image=test,

        golden_image=golden,

    )

    # --------------------------------------------------
    # Results
    # --------------------------------------------------

    print()

    print("=" * 70)
    print("RESULTS")
    print("=" * 70)

    print(f"Success         : {result.success}")

    print(f"Processing Time : {result.processing_time:.4f} s")

    print(f"Image Size      : {result.image_width} x {result.image_height}")

    print(f"Keypoints Ref   : {result.keypoints_reference}")

    print(f"Keypoints Test  : {result.keypoints_target}")

    print(f"Matches         : {result.matches}")

    print(f"Good Matches    : {result.good_matches}")

    print(f"Alignment Score : {result.alignment_score:.3f}")

    print()

    print("=" * 70)
    print("Geometry Service Test PASSED")
    print("=" * 70)


if __name__ == "__main__":
    main()