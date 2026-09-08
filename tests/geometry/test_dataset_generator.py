"""
Test Geometry Dataset Generator

Author : chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path

import cv2

from geometry.dataset_generator import GeometryDatasetGenerator


# ======================================================
# Project Root
# ======================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

# ======================================================
# Dataset
# ======================================================

IMAGE_FOLDER = (
    PROJECT_ROOT
    / "datasets"
    / "raw"
    / "DeepPCB"
    / "train"
    / "images"
)

image_path = sorted(
    IMAGE_FOLDER.glob("*.jpg")
)[0]

image = cv2.imread(str(image_path))

if image is None:
    raise RuntimeError(
        "Cannot load image."
    )

# ======================================================
# Output
# ======================================================

OUTPUT_DIR = (
    PROJECT_ROOT
    / "experiments"
    / "geometry"
    / "generated"
)

generator = GeometryDatasetGenerator(
    OUTPUT_DIR
)

# ======================================================
# Save Golden
# ======================================================

generator.save(
    image,
    "golden.jpg"
)

# ======================================================
# Rotation
# ======================================================

rot5 = generator.rotate(image, 5)
rot10 = generator.rotate(image, 10)
rot15 = generator.rotate(image, 15)

generator.save(rot5, "rotation_5.jpg")
generator.save(rot10, "rotation_10.jpg")
generator.save(rot15, "rotation_15.jpg")

# ======================================================
# Translation
# ======================================================

translated = generator.translate(
    image,
    tx=30,
    ty=20
)

generator.save(
    translated,
    "translation.jpg"
)

# ======================================================
# Scale
# ======================================================

scaled = generator.scale(
    image,
    factor=1.15
)

generator.save(
    scaled,
    "scale.jpg"
)

print("=" * 60)
print("Geometry Dataset Generator Test PASSED")
print("=" * 60)
print("Generated files:")
print(OUTPUT_DIR)