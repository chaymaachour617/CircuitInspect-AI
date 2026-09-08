"""
Detection Utils Test

Unit test for detection utilities.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path

import numpy as np

from detection.utils import (
    image_size,
    load_image,
    print_image_info,
    save_image,
    validate_image,
)


def main():

    print()

    print("=" * 60)
    print("DETECTION UTILS TEST")
    print("=" * 60)

    # ======================================================
    # Create Test Image
    # ======================================================

    image = np.zeros(

        (480, 640, 3),

        dtype=np.uint8,

    )

    print()

    print("Image created      : OK")

    # ======================================================
    # Validation
    # ======================================================

    valid = validate_image(image)

    print(f"Image valid        : {valid}")

    # ======================================================
    # Image Size
    # ======================================================

    width, height = image_size(image)

    print(f"Width              : {width}")

    print(f"Height             : {height}")

    # ======================================================
    # Save
    # ======================================================

    output_path = Path(
        "tests/detection/test_image.jpg"
    )

    save_image(
        image,
        output_path,
    )

    print(
        f"Image saved        : {output_path.exists()}"
    )

    # ======================================================
    # Load
    # ======================================================

    loaded_image = load_image(
        output_path
    )

    print(
        f"Image loaded       : "
        f"{loaded_image is not None}"
    )

    # ======================================================
    # Information
    # ======================================================

    print()

    print_image_info(
        loaded_image
    )

    # ======================================================
    # Cleanup
    # ======================================================

    if output_path.exists():

        output_path.unlink()

        print("Temporary image    : Deleted")

    print()

    print("=" * 60)

    print("Test completed successfully.")

    print("=" * 60)


if __name__ == "__main__":

    main()