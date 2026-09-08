"""
Barcode Detector

QR Code detector using OpenCV.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

import time

import cv2
import numpy as np

from barcode.barcode_result import (
    Barcode,
    BarcodeResult,
)


class BarcodeDetector:
    """
    QR Code detector based on OpenCV.
    """

    def __init__(self) -> None:

        self.detector = cv2.QRCodeDetector()

    # ==========================================================
    # PROPERTIES
    # ==========================================================

    @property
    def is_ready(self) -> bool:
        """
        Return True if the detector is initialized.
        """

        return self.detector is not None

    # ==========================================================
    # DETECTION
    # ==========================================================

    def detect(
        self,
        image: np.ndarray,
    ) -> BarcodeResult:
        """
        Detect QR Codes.

        Parameters
        ----------
        image : numpy.ndarray

        Returns
        -------
        BarcodeResult
        """

        if image is None:

            raise ValueError(
                "Input image is None."
            )

        if not isinstance(image, np.ndarray):

            raise TypeError(
                "Image must be a numpy.ndarray."
            )

        start = time.perf_counter()

        result = BarcodeResult()

        result.image_height = image.shape[0]

        result.image_width = image.shape[1]

        try:

            value, points, _ = self.detector.detectAndDecode(
                image
            )

        except Exception as error:

            raise RuntimeError(
                f"QR detection failed: {error}"
            ) from error

        result.inference_time = (

            time.perf_counter() - start

        )

        if points is None or value == "":

            return result

        points = points.astype(int)[0]

        x = int(points[:, 0].min())

        y = int(points[:, 1].min())

        width = int(points[:, 0].max() - x)

        height = int(points[:, 1].max() - y)

        barcode = Barcode(

            barcode_type="QR Code",

            value=value,

            confidence=1.0,

            bbox=(

                x,

                y,

                width,

                height,

            ),

        )

        result.add_barcode(
            barcode
        )

        return result

    # ==========================================================
    # SUMMARY
    # ==========================================================

    def summary(self) -> None:
        """
        Display detector information.
        """

        print("=" * 60)

        print("BARCODE DETECTOR")

        print("=" * 60)

        print("Engine     : OpenCV QRCodeDetector")

        print(f"Ready      : {self.is_ready}")

        print("=" * 60)