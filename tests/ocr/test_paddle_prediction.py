import cv2

from ocr.paddle_ocr_engine import PaddleOCREngine

# ==========================================================
# LOAD IMAGE
# ==========================================================

image = cv2.imread(
    "tests/assets/ocr/sample.jpg"
)

if image is None:

    raise FileNotFoundError(
        "Image not found."
    )

# ==========================================================
# OCR
# ==========================================================

ocr = PaddleOCREngine()

ocr.load_engine()

result = ocr.read(image)

print(result)