"""
Test Geometry Difference Engine

Author : Chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path

import cv2
import matplotlib.pyplot as plt

from geometry.config import GeometryConfig
from geometry.feature_detector import ORBFeatureDetector
from geometry.matcher import GeometryMatcher
from geometry.homography import GeometryHomography
from geometry.aligner import GeometryAligner
from geometry.difference import GeometryDifference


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
print("Geometry Difference Test")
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

GeometryHomography.print_statistics(mask)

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
# Difference Engine
# ==========================================================

difference_engine = GeometryDifference(
    threshold=25,
    min_area=20,
    kernel_size=3
)

results = difference_engine.detect(
    golden,
    aligned
)

difference = results["difference"]
gray = results["gray"]
binary = results["binary"]
output = results["output"]
detected = results["detected"]

difference_rgb = cv2.cvtColor(
    difference,
    cv2.COLOR_BGR2RGB
)

output_rgb = cv2.cvtColor(
    output,
    cv2.COLOR_BGR2RGB
)

print(f"Detected Regions : {detected}")

# ==========================================================
# Save
# ==========================================================

OUTPUT_DIR = (
    PROJECT_ROOT
    / "experiments"
    / "geometry"
    / "difference"
)

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True
)

GeometryDifference.save(
    difference,
    OUTPUT_DIR / "difference.jpg"
)

GeometryDifference.save(
    binary,
    OUTPUT_DIR / "binary.jpg"
)

GeometryDifference.save(
    output,
    OUTPUT_DIR / "detected.jpg"
)

# ==========================================================
# Display
# ==========================================================

plt.figure(figsize=(18,10))

plt.subplot(2,3,1)
plt.imshow(golden_rgb)
plt.title("Golden PCB")
plt.axis("off")

plt.subplot(2,3,2)
plt.imshow(aligned_rgb)
plt.title("Aligned PCB")
plt.axis("off")

plt.subplot(2,3,3)
plt.imshow(difference_rgb)
plt.title("Difference")
plt.axis("off")

plt.subplot(2,3,4)
plt.imshow(gray, cmap="gray")
plt.title("Gray")
plt.axis("off")

plt.subplot(2,3,5)
plt.imshow(binary, cmap="gray")
plt.title("Binary")
plt.axis("off")

plt.subplot(2,3,6)
plt.imshow(output_rgb)
plt.title("Detected Differences")
plt.axis("off")

plt.tight_layout()
plt.show()

print()
print("=" * 60)
print("Geometry Difference Test PASSED")
print("=" * 60)