"""
Geometry Homography

Estimate the homography matrix between two PCB images.

Author : Chayma Achour
Project : CircuitInspect AI
"""

import cv2
import numpy as np


class GeometryHomography:
    """
    Estimate homography using feature correspondences.

    This class computes the projective transformation
    between a reference PCB (Golden Board) and a test PCB.
    """

    @staticmethod
    def compute(
        keypoints1,
        keypoints2,
        matches,
        ransac_threshold=5.0
    ):
        """
        Compute the homography matrix using RANSAC.

        Parameters
        ----------
        keypoints1 : list
            Keypoints from the reference (Golden PCB).

        keypoints2 : list
            Keypoints from the test PCB.

        matches : list
            Feature matches.

        ransac_threshold : float
            Maximum reprojection error allowed by RANSAC.

        Returns
        -------
        H : ndarray
            Homography matrix.

        mask : ndarray
            Inlier / outlier mask.
        """

        if len(matches) < 4:
            raise RuntimeError(
                "At least four matches are required to compute a homography."
            )

        src_pts = np.float32(
            [
                keypoints1[m.queryIdx].pt
                for m in matches
            ]
        ).reshape(-1, 1, 2)

        dst_pts = np.float32(
            [
                keypoints2[m.trainIdx].pt
                for m in matches
            ]
        ).reshape(-1, 1, 2)

        H, mask = cv2.findHomography(
            src_pts,
            dst_pts,
            cv2.RANSAC,
            ransac_threshold
        )

        if H is None:
            raise RuntimeError(
                "Homography estimation failed."
            )

        return H, mask

    @staticmethod
    def count_inliers(mask):
        """
        Count RANSAC inliers.

        Parameters
        ----------
        mask : ndarray

        Returns
        -------
        int
        """

        if mask is None:
            return 0

        return int(mask.sum())

    @staticmethod
    def count_outliers(mask):
        """
        Count RANSAC outliers.

        Parameters
        ----------
        mask : ndarray

        Returns
        -------
        int
        """

        if mask is None:
            return 0

        return len(mask) - int(mask.sum())

    @staticmethod
    def print_statistics(mask):
        """
        Display homography statistics.

        Parameters
        ----------
        mask : ndarray
        """

        inliers = GeometryHomography.count_inliers(mask)
        outliers = GeometryHomography.count_outliers(mask)

        print("=" * 60)
        print("Homography Statistics")
        print("=" * 60)
        print(f"Inliers  : {inliers}")
        print(f"Outliers : {outliers}")
        print("=" * 60)