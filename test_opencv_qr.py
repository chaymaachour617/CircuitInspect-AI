from pathlib import Path

import cv2

print("=" * 60)
print("OpenCV QR TEST")
print("=" * 60)

image_path = Path("tests/assets/qr_test.png")

print("Image :", image_path)

image = cv2.imread(str(image_path))

if image is None:
    raise FileNotFoundError(
        f"Unable to load image: {image_path}"
    )

detector = cv2.QRCodeDetector()

value, points, _ = detector.detectAndDecode(image)

print()

print("Decoded value:")
print(value)

print()

print("Points:")
print(points)

print()

if value:
    print("QR Code detected successfully.")
else:
    print("No QR Code detected.")