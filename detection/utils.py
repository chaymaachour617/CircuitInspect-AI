"""
Detection Utilities

Utility functions for the Detection Engine.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

from pathlib import Path

import cv2
import numpy as np


# ==========================================================
# IMAGE
# ==========================================================

def load_image(
    image_path: str | Path,
) -> np.ndarray:
    """
    Load an image from disk.
    """

    image_path = Path(image_path)

    if not image_path.exists():

        raise FileNotFoundError(
            f"Image not found: {image_path}"
        )

    image = cv2.imread(
        str(image_path)
    )

    if image is None:

        raise ValueError(
            f"Cannot read image: {image_path}"
        )

    return image


# ==========================================================
# SAVE
# ==========================================================

def save_image(
    image: np.ndarray,
    output_path: str | Path,
) -> None:
    """
    Save image to disk.
    """

    output_path = Path(output_path)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    cv2.imwrite(
        str(output_path),
        image,
    )


# ==========================================================
# VALIDATION
# ==========================================================

def validate_image(
    image: np.ndarray,
) -> bool:
    """
    Validate image.
    """

    if image is None:

        return False

    if not isinstance(
        image,
        np.ndarray,
    ):

        return False

    return image.size > 0


# ==========================================================
# INFORMATION
# ==========================================================

def image_size(
    image: np.ndarray,
) -> tuple[int, int]:
    """
    Return image width and height.
    """

    height, width = image.shape[:2]

    return width, height


# ==========================================================
# SUMMARY
# ==========================================================

def print_image_info(
    image: np.ndarray,
) -> None:
    """
    Print image information.
    """

    width, height = image_size(image)

    print("=" * 60)

    print("IMAGE INFORMATION")

    print("=" * 60)

    print(f"Width    : {width}")

    print(f"Height   : {height}")

    print(f"Channels : {image.shape[2]}")

    print(f"Dtype    : {image.dtype}")

    print("=" * 60)