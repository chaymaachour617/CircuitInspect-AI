import cv2

from services.ocr_service import OCRService

print("=" * 70)
print("OCR SERVICE TEST")
print("=" * 70)

image = cv2.imread(
    "tests/assets/ocr/sample.jpg"
)

assert image is not None

print("Image loaded successfully.")

service = OCRService()

service.summary()

result = service.detect(image)

print()

print("=" * 70)
print("RESULTS")
print("=" * 70)

print(f"Texts detected : {len(result)}")
print(f"Inference      : {result.inference_time:.3f} s")

print()

for text in result:

    print(text.text)
    print(text.confidence)
    print(text.bbox)
    print("-" * 40)

print()

print("=" * 70)
print("OCR Service Test PASSED")
print("=" * 70)