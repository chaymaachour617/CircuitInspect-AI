"""
Test ORB Feature Detector

Ce script teste le détecteur ORB sur une image du dataset.

Auteur : chayma Achour
Projet : CircuitInspect AI
"""

from pathlib import Path

import cv2
import matplotlib.pyplot as plt

from geometry.config import GeometryConfig
from geometry.feature_detector import ORBFeatureDetector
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

# Vérification du dossier

if not IMAGE_FOLDER.exists():
    raise FileNotFoundError(
        f"Image folder not found:\n{IMAGE_FOLDER}"
    )

# ==========================================================
# Load first image automatically
# ==========================================================

image_list = sorted(IMAGE_FOLDER.glob("*.jpg"))

if len(image_list) == 0:
    raise RuntimeError(
        f"No images found inside:\n{IMAGE_FOLDER}"
    )

image_path = image_list[0]

print("=" * 60)
print("Selected image:")
print(image_path)
print("=" * 60)

image = cv2.imread(str(image_path))

if image is None:
    raise RuntimeError(
        f"Cannot load image:\n{image_path}"
    )

image_rgb = cv2.cvtColor(
    image,
    cv2.COLOR_BGR2RGB
)

# ==========================================================
# Initialize Detector
# ==========================================================

config = GeometryConfig()

detector = ORBFeatureDetector(config)

# ==========================================================
# Detect Features
# ==========================================================

keypoints, descriptors = detector.detect(image)

print(f"Detected keypoints : {len(keypoints)}")

if descriptors is None:
    print("No descriptors detected.")
else:
    print("Descriptor shape :", descriptors.shape)

# ==========================================================
# Visualization
# ==========================================================

output = GeometryVisualizer.draw_keypoints(
    image_rgb,
    keypoints
)

plt.figure(figsize=(10, 10))
plt.imshow(output)
plt.title(f"ORB Features ({len(keypoints)} keypoints)")
plt.axis("off")
plt.tight_layout()
plt.show()

print("=" * 60)
print("Feature Detector Test PASSED")
print("=" * 60)