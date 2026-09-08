import cv2

# Lire l'image originale
image = cv2.imread("tests/assets/golden_pcb.jpg")

if image is None:
    raise FileNotFoundError("golden_pcb.jpg not found")

height, width = image.shape[:2]

# Centre de rotation
center = (width // 2, height // 2)

# Rotation de 5 degrés
matrix = cv2.getRotationMatrix2D(center, 5, 1.0)

rotated = cv2.warpAffine(
    image,
    matrix,
    (width, height)
)

# Sauvegarder
cv2.imwrite(
    "tests/assets/test_pcb.jpg",
    rotated
)

print("Images created successfully!")