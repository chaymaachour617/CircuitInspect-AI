"""
Test Geometry Matcher

Author : chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path

import cv2

from geometry.config import GeometryConfig
from geometry.feature_detector import ORBFeatureDetector
from geometry.matcher import GeometryMatcher
from geometry.visualizer import GeometryVisualizer


# ==========================================================
# Project Root
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

# ==========================================================
# Dataset
# ==========================================================

IMAGE_FOLDER = (
    PROJECT_ROOT
    / "datasets"
    / "raw"
    / "DeepPCB"
    / "train"
    / "images"
)

if not IMAGE_FOLDER.exists():
    raise FileNotFoundError(
        f"Image folder not found:\n{IMAGE_FOLDER}"
    )

images = sorted(IMAGE_FOLDER.glob("*.jpg"))

if len(images) < 2:
    raise RuntimeError(
        "At least two images are required."
    )

image1_path = images[0]
image2_path = images[1]

print("=" * 60)
print("Selected Images")
print("=" * 60)
print(image1_path.name)
print(image2_path.name)
print("=" * 60)

# ==========================================================
# Load Images
# ==========================================================

image1 = cv2.imread(str(image1_path))
image2 = cv2.imread(str(image2_path))

if image1 is None:
    raise RuntimeError(
        f"Cannot load {image1_path}"
    )

if image2 is None:
    raise RuntimeError(
        f"Cannot load {image2_path}"
    )

image1_rgb = cv2.cvtColor(
    image1,
    cv2.COLOR_BGR2RGB
)

image2_rgb = cv2.cvtColor(
    image2,
    cv2.COLOR_BGR2RGB
)

# ==========================================================
# Feature Detection
# ==========================================================

config = GeometryConfig()

detector = ORBFeatureDetector(config)

kp1, des1 = detector.detect(image1)
kp2, des2 = detector.detect(image2)

print(f"Image 1 keypoints : {len(kp1)}")
print(f"Image 2 keypoints : {len(kp2)}")

# ==========================================================
# Feature Matching
# ==========================================================

matcher = GeometryMatcher()

good_matches = matcher.match(
    des1,
    des2
)

matcher.print_statistics(
    good_matches
)

best_matches = matcher.get_best_matches(
    good_matches,
    max_matches=50
)

print(f"Displayed matches : {len(best_matches)}")

# ==========================================================
# Visualization
# ==========================================================

output = GeometryVisualizer.draw_matches(
    image1_rgb,
    kp1,
    image2_rgb,
    kp2,
    best_matches
)

GeometryVisualizer.show(
    output,
    title="ORB KNN Matching + Lowe Ratio Test"
)

print("=" * 60)
print("Geometry Matcher Test PASSED")
print("=" * 60)