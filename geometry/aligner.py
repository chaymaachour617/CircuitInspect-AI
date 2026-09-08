"""
Geometry Aligner

Align a PCB image to a Golden PCB using a homography matrix.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path

import cv2
import numpy as np


class GeometryAligner:
    """
    Align PCB images using a homography matrix.
    """

    @staticmethod
    def align(
        image,
        homography,
        output_size,
        inverse=True
    ):
        """
        Align a PCB image.

        Parameters
        ----------
        image : ndarray
            Test PCB image.

        homography : ndarray
            Homography matrix.

        output_size : tuple
            (width, height)

        inverse : bool
            If True, invert the homography matrix before warping.

        Returns
        -------
        ndarray
            Aligned image.
        """

        if homography is None:
            raise RuntimeError(
                "Homography matrix is None."
            )

        H = homography.copy()

        if inverse:
            H = np.linalg.inv(H)

        aligned = cv2.warpPerspective(
            image,
            H,
            output_size,
            flags=cv2.INTER_LINEAR,
            borderMode=cv2.BORDER_CONSTANT,
            borderValue=(255, 255, 255)
        )

        return aligned

    @staticmethod
    def overlay(
        golden,
        aligned,
        alpha=0.5
    ):
        """
        Overlay two aligned images.

        Parameters
        ----------
        golden : ndarray

        aligned : ndarray

        alpha : float

        Returns
        -------
        ndarray
        """

        return cv2.addWeighted(
            golden,
            alpha,
            aligned,
            1.0 - alpha,
            0
        )

    @staticmethod
    def resize(
        image,
        size
    ):
        """
        Resize image.
        """

        return cv2.resize(
            image,
            size,
            interpolation=cv2.INTER_LINEAR
        )

    @staticmethod
    def crop(
        image,
        x,
        y,
        width,
        height
    ):
        """
        Crop image.
        """

        return image[
            y:y + height,
            x:x + width
        ]

    @staticmethod
    def save(
        image,
        output_path
    ):
        """
        Save image.
        """

        output_path = Path(output_path)

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        success = cv2.imwrite(
            str(output_path),
            image
        )

        if not success:
            raise RuntimeError(
                f"Cannot save image : {output_path}"
            )

    @staticmethod
    def difference(
        golden,
        aligned
    ):
        """
        Compute absolute difference between two aligned images.

        Returns
        -------
        ndarray
        """

        return cv2.absdiff(
            golden,
            aligned
        )