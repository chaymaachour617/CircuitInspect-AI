"""
Test Geometry Aligner

Author : Chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path

import cv2
import matplotlib.pyplot as plt
import numpy as np

from geometry.config import GeometryConfig
from geometry.feature_detector import ORBFeatureDetector
from geometry.matcher import GeometryMatcher
from geometry.homography import GeometryHomography
from geometry.aligner import GeometryAligner


# ==========================================================
# Project Root
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

# ==========================================================
# Dataset
# ==========================================================

DATASET_DIR = (
    PROJECT_ROOT
    / "experiments"
    / "geometry"
    / "generated"
)

golden_path = DATASET_DIR / "golden.jpg"
test_path = DATASET_DIR / "rotation_10.jpg"

if not golden_path.exists():
    raise FileNotFoundError(golden_path)

if not test_path.exists():
    raise FileNotFoundError(test_path)

print("=" * 60)
print("Geometry Alignment Test")
print("=" * 60)

# ==========================================================
# Load Images
# ==========================================================

golden = cv2.imread(str(golden_path))
test = cv2.imread(str(test_path))

if golden is None:
    raise RuntimeError("Cannot load Golden image.")

if test is None:
    raise RuntimeError("Cannot load Test image.")

golden_rgb = cv2.cvtColor(
    golden,
    cv2.COLOR_BGR2RGB
)

test_rgb = cv2.cvtColor(
    test,
    cv2.COLOR_BGR2RGB
)

# ==========================================================
# Feature Detection
# ==========================================================

config = GeometryConfig()

detector = ORBFeatureDetector(config)

kp1, des1 = detector.detect(golden)
kp2, des2 = detector.detect(test)

print(f"Golden keypoints : {len(kp1)}")
print(f"Test keypoints   : {len(kp2)}")

# ==========================================================
# Feature Matching
# ==========================================================

matcher = GeometryMatcher()

matches = matcher.match(
    des1,
    des2
)

matches = matcher.get_best_matches(
    matches,
    max_matches=100
)

print(f"Good Matches : {len(matches)}")

# ==========================================================
# Homography
# ==========================================================

H, mask = GeometryHomography.compute(
    kp1,
    kp2,
    matches
)

print("\nHomography Matrix\n")
print(H)

GeometryHomography.print_statistics(mask)

print("\nDeterminant :", np.linalg.det(H))

# ==========================================================
# Alignment
# ==========================================================

height, width = golden.shape[:2]

aligned = GeometryAligner.align(
    image=test,
    homography=H,
    output_size=(width, height),
    inverse=True
)

aligned_rgb = cv2.cvtColor(
    aligned,
    cv2.COLOR_BGR2RGB
)

# ==========================================================
# Overlay
# ==========================================================

overlay = GeometryAligner.overlay(
    golden,
    aligned,
    alpha=0.5
)

overlay_rgb = cv2.cvtColor(
    overlay,
    cv2.COLOR_BGR2RGB
)

# ==========================================================
# Save
# ==========================================================

OUTPUT_DIR = (
    PROJECT_ROOT
    / "experiments"
    / "geometry"
    / "aligned"
)

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True
)

GeometryAligner.save(
    aligned,
    OUTPUT_DIR / "aligned.jpg"
)

GeometryAligner.save(
    overlay,
    OUTPUT_DIR / "overlay.jpg"
)

print("\nAligned image saved.")
print("Overlay image saved.")

# ==========================================================
# Display
# ==========================================================

plt.figure(figsize=(20, 6))

plt.subplot(1, 4, 1)
plt.imshow(golden_rgb)
plt.title("Golden PCB")
plt.axis("off")

plt.subplot(1, 4, 2)
plt.imshow(test_rgb)
plt.title("Rotated PCB")
plt.axis("off")

plt.subplot(1, 4, 3)
plt.imshow(aligned_rgb)
plt.title("Aligned PCB")
plt.axis("off")

plt.subplot(1, 4, 4)
plt.imshow(overlay_rgb)
plt.title("Overlay")
plt.axis("off")

plt.tight_layout()
plt.show()

print()
print("=" * 60)
print("Geometry Alignment Test PASSED")
print("=" * 60)