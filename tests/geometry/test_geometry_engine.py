"""
Geometry Engine Test

Author : Chayma Achour
Project : CircuitInspect AI
"""

import cv2

from geometry.config import GeometryConfig
from geometry.geometry_engine import GeometryEngine


def main():

    print("=" * 70)
    print("GEOMETRY ENGINE TEST")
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
            "Unable to load golden PCB."
        )

    if test is None:
        raise FileNotFoundError(
            "Unable to load test PCB."
        )

    # --------------------------------------------------
    # Engine
    # --------------------------------------------------

    config = GeometryConfig()

    engine = GeometryEngine(
        config=config
    )

    engine.summary()

    # --------------------------------------------------
    # Processing
    # --------------------------------------------------

    result = engine.process(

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

    print(f"Success             : {result.success}")
    print(f"Processing Time     : {result.processing_time:.4f} s")

    print(f"Image Size          : {result.image_width} x {result.image_height}")

    print(f"Reference Keypoints : {result.keypoints_reference}")
    print(f"Target Keypoints    : {result.keypoints_target}")

    print(f"Matches             : {result.matches}")

    print(f"Good Matches        : {result.good_matches}")

    print(f"Alignment Score     : {result.alignment_score:.3f}")

    print("=" * 70)

    print("Geometry Engine Test PASSED")

    print("=" * 70)


if __name__ == "__main__":

    main()