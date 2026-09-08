"""
Test Geometry Homography

Author : Chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path

import cv2

from geometry.config import GeometryConfig
from geometry.feature_detector import ORBFeatureDetector
from geometry.matcher import GeometryMatcher
from geometry.homography import GeometryHomography
from geometry.visualizer import GeometryVisualizer

# ==========================================================
# Project Root
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

# ==========================================================
# Generated Dataset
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
print("Geometry Homography Test")
print("=" * 60)
print(f"Golden Image : {golden_path.name}")
print(f"Test Image   : {test_path.name}")
print("=" * 60)

# ==========================================================
# Load Images
# ==========================================================

golden = cv2.imread(str(golden_path))
test = cv2.imread(str(test_path))

if golden is None:
    raise RuntimeError("Cannot load Golden PCB.")

if test is None:
    raise RuntimeError("Cannot load Test PCB.")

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

print(f"Golden Keypoints : {len(kp1)}")
print(f"Test Keypoints   : {len(kp2)}")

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
# Draw Matches
# ==========================================================

matches_image = GeometryVisualizer.draw_matches(
    golden_rgb,
    kp1,
    test_rgb,
    kp2,
    matches
)

GeometryVisualizer.show(
    matches_image,
    title="Feature Matches"
)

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

# ==========================================================
# Test Completed
# ==========================================================

print("\n")
print("=" * 60)
print("Geometry Homography Test PASSED")
print("=" * 60)