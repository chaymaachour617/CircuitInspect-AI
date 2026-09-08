"""
Paddle OCR Engine

Industrial implementation of PaddleOCR.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

import time

import numpy as np

from paddleocr import PaddleOCR

from ocr.base_ocr import BaseOCR
from ocr.ocr_result import (
    OCRResult,
    OCRText,
)


class PaddleOCREngine(BaseOCR):
    """
    PaddleOCR implementation.

    This class wraps PaddleOCR and converts
    its predictions into OCRResult.
    """

    def __init__(
        self,
        language: str = "en",
        use_gpu: bool = False,
    ) -> None:

        super().__init__(
            language=language,
            use_gpu=use_gpu,
        )

    # ==========================================================
    # LOAD ENGINE
    # ==========================================================

    def load_engine(self) -> None:
        """
        Load PaddleOCR model.
        """

        if self.engine is not None:
            return

        print("=" * 60)
        print("Loading PaddleOCR...")
        print("=" * 60)

        # PaddleOCR 3.x API: device parameter and disable mkldnn for stability
        device = "gpu" if self.use_gpu else "cpu"
        try:
            self.engine = PaddleOCR(
                lang=self.language,
                device=device,
                enable_mkldnn=False,
            )
        except (TypeError, ValueError):
            self.engine = PaddleOCR(
                lang=self.language,
                use_angle_cls=False,
                use_gpu=self.use_gpu,
            )

        print("PaddleOCR loaded successfully.")

    # ==========================================================
    # OCR
    # ==========================================================

    def read(
        self,
        image: np.ndarray,
    ) -> OCRResult:
        """
        Read text from image.

        Parameters
        ----------
        image : ndarray

        Returns
        -------
        OCRResult
        """

        if self.engine is None:
            raise RuntimeError(
                "PaddleOCR is not loaded."
            )

        if image is None:
            raise ValueError(
                "Image cannot be None."
            )

        if not isinstance(image, np.ndarray):
            raise TypeError(
                "Image must be a numpy array."
            )

        start_time = time.perf_counter()

        # Support PaddleOCR 3.x (predict) and 2.x (ocr)
        if hasattr(self.engine, "predict"):
            prediction = self.engine.predict(image)
        else:
            prediction = self.engine.ocr(
                image,
                cls=False,
            )

        elapsed = time.perf_counter() - start_time

        result = OCRResult()

        result.inference_time = elapsed
        result.image_width = image.shape[1]
        result.image_height = image.shape[0]

        self._convert_prediction(
            prediction,
            result,
        )

        return result

    # ==========================================================
    # CONVERT PREDICTION
    # ==========================================================

    def _convert_prediction(
        self,
        prediction,
        result: OCRResult,
    ) -> None:
        """
        Convert PaddleOCR output into OCRResult.
        """

        if prediction is None:
            return

        if len(prediction) == 0:
            return

        # PaddleOCR 3.x output format (dict-like with rec_texts, rec_scores, rec_polys)
        p0 = prediction[0]
        if hasattr(p0, "__getitem__") and "rec_texts" in p0:
            try:
                texts = p0.get("rec_texts", [])
                scores = p0.get("rec_scores", [])
                polys = p0.get("rec_polys", [])
                boxes = p0.get("rec_boxes", [])

                for i, text in enumerate(texts):
                    score = float(scores[i]) if i < len(scores) else 1.0
                    if i < len(polys) and len(polys[i]) > 0:
                        pts = polys[i]
                        xs = [pt[0] for pt in pts]
                        ys = [pt[1] for pt in pts]
                        x = int(min(xs))
                        y = int(min(ys))
                        w = int(max(xs) - min(xs))
                        h = int(max(ys) - min(ys))
                    elif i < len(boxes) and len(boxes[i]) >= 4:
                        b = boxes[i]
                        x, y = int(b[0]), int(b[1])
                        w, h = int(b[2] - b[0]), int(b[3] - b[1])
                    else:
                        x, y, w, h = 0, 0, 0, 0

                    result.add_text(
                        OCRText(
                            text=str(text),
                            confidence=score,
                            bbox=(x, y, w, h),
                        )
                    )
                return
            except Exception as e:
                print(f"PaddleOCR 3.x conversion error: {e}")
                return

        # PaddleOCR 2.x output format (list of lines with [box, (text, conf)])
        try:
            lines = prediction[0]
        except Exception:
            return

        if lines is None:
            return

        for line in lines:

            try:

                box = line[0]

                text = line[1][0]

                confidence = float(line[1][1])

                xs = [point[0] for point in box]
                ys = [point[1] for point in box]

                x = int(min(xs))
                y = int(min(ys))
                w = int(max(xs) - min(xs))
                h = int(max(ys) - min(ys))

                result.add_text(

                    OCRText(

                        text=text,

                        confidence=confidence,

                        bbox=(x, y, w, h),

                    )

                )

            except Exception as e:

                print(
                    f"Conversion error: {e}"
                )

                continue

    # ==========================================================
    # SUMMARY
    # ==========================================================

    def summary(self) -> None:

        print("=" * 60)

        print("PADDLE OCR ENGINE")

        print("=" * 60)

        print(
            f"Language : {self.language}"
        )

        print(
            f"GPU      : {self.use_gpu}"
        )

        print(
            f"Loaded   : {self.is_loaded}"
        )

        print("=" * 60)