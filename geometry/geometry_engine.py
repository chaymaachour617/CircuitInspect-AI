"""
Geometry Engine

Industrial geometry processing pipeline for PCB alignment.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

import time

import numpy as np

from geometry.config import GeometryConfig
from geometry.feature_detector import ORBFeatureDetector
from geometry.matcher import GeometryMatcher
from geometry.homography import GeometryHomography
from geometry.aligner import GeometryAligner
from geometry.difference import GeometryDifference
from geometry.geometry_result import GeometryResult


class GeometryEngine:
    """
    Industrial geometry engine.

    Pipeline
    --------
    1. Feature Detection
    2. Feature Matching
    3. Homography Estimation
    4. Image Alignment
    5. Difference Detection
    """

    def __init__(
        self,
        config: GeometryConfig | None = None,
    ) -> None:
        """
        Initialize geometry engine.
        """

        self.config = config or GeometryConfig()

        # ------------------------------------------
        # Components
        # ------------------------------------------

        self.feature_detector = ORBFeatureDetector(
            self.config
        )

        self.matcher = GeometryMatcher(
            ratio=self.config.good_match_ratio
        )

        self.aligner = GeometryAligner()

        self.difference = GeometryDifference()

    # ==========================================================
    # FEATURE DETECTION
    # ==========================================================

    def _detect_features(
        self,
        image: np.ndarray,
    ):
        """
        Detect keypoints and descriptors.

        Parameters
        ----------
        image : numpy.ndarray

        Returns
        -------
        tuple
            (keypoints, descriptors)
        """

        if image is None:

            raise ValueError(
                "Input image is None."
            )

        return self.feature_detector.detect(
            image
        )

    # ==========================================================
    # FEATURE MATCHING
    # ==========================================================

    def _match_features(
        self,
        descriptors_reference,
        descriptors_target,
    ):
        """
        Match feature descriptors.

        Parameters
        ----------
        descriptors_reference

        descriptors_target

        Returns
        -------
        list
            Good feature matches.
        """

        matches = self.matcher.match(

            descriptors_reference,

            descriptors_target,

        )

        matches = self.matcher.get_best_matches(

            matches,

            max_matches=self.config.max_features,

        )

        return matches
            # ==========================================================
    # HOMOGRAPHY
    # ==========================================================

    def _compute_homography(
        self,
        keypoints_reference,
        keypoints_target,
        matches,
    ):
        """
        Compute homography matrix.

        Parameters
        ----------
        keypoints_reference

        keypoints_target

        matches

        Returns
        -------
        tuple
            (homography, mask)
        """

        homography, mask = GeometryHomography.compute(

            keypoints_reference,

            keypoints_target,

            matches,

            ransac_threshold=self.config.ransac_threshold,

        )

        return homography, mask

    # ==========================================================
    # IMAGE ALIGNMENT
    # ==========================================================

    def _align_image(
        self,
        image: np.ndarray,
        homography,
        golden_image: np.ndarray,
    ):
        """
        Align PCB image.

        Parameters
        ----------
        image

        homography

        golden_image

        Returns
        -------
        ndarray
            Aligned image.
        """

        height, width = golden_image.shape[:2]

        aligned = self.aligner.align(

            image=image,

            homography=homography,

            output_size=(width, height),

        )

        return aligned
            # ==========================================================
    # DIFFERENCE DETECTION
    # ==========================================================

    def _compute_difference(
        self,
        golden_image: np.ndarray,
        aligned_image: np.ndarray,
    ):
        """
        Compute visual differences.

        Parameters
        ----------
        golden_image : numpy.ndarray

        aligned_image : numpy.ndarray

        Returns
        -------
        dict
            Difference results.
        """

        return self.difference.detect(

            golden=golden_image,

            aligned=aligned_image,

        )

    # ==========================================================
    # BUILD RESULT
    # ==========================================================

    def _build_result(
        self,
        *,
        image,
        aligned_image,
        homography,
        mask,
        keypoints_reference,
        keypoints_target,
        matches,
        difference,
        processing_time,
    ) -> GeometryResult:
        """
        Build GeometryResult.
        """

        result = GeometryResult()

        result.success = True

        result.processing_time = processing_time

        result.image_height = image.shape[0]

        result.image_width = image.shape[1]

        result.aligned_image = aligned_image

        result.difference_image = difference["difference"]

        result.homography_matrix = homography

        result.keypoints_reference = len(
            keypoints_reference
        )

        result.keypoints_target = len(
            keypoints_target
        )

        result.matches = len(matches)

        result.good_matches = (
            GeometryHomography.count_inliers(mask)
        )

        if result.matches > 0:

            result.alignment_score = (
                result.good_matches / max(result.matches, 1)
            )

        return result
    # ==========================================================
    # PROCESS
    # ==========================================================

    def process(
        self,
        image: np.ndarray,
        golden_image: np.ndarray,
    ) -> GeometryResult:
        """
        Complete geometry pipeline.

        Parameters
        ----------
        image : numpy.ndarray
            PCB image.

        golden_image : numpy.ndarray
            Golden PCB.

        Returns
        -------
        GeometryResult
        """

        if image is None:
            raise ValueError(
                "Input image is None."
            )

        if golden_image is None:
            raise ValueError(
                "Golden image is None."
            )

        start = time.perf_counter()

        try:

            # --------------------------------------
            # Feature Detection
            # --------------------------------------

            kp_ref, desc_ref = self._detect_features(
                golden_image
            )

            kp_target, desc_target = self._detect_features(
                image
            )
            if desc_ref is None or desc_target is None:
               raise RuntimeError(
                "No descriptors detected."
         )

            # --------------------------------------
            # Feature Matching
            # --------------------------------------

            matches = self._match_features(
                desc_ref,
                desc_target,
            )
            if len(matches) < 4:
              raise RuntimeError(
             "Not enough matches to compute homography."
            )

            # --------------------------------------
            # Homography
            # --------------------------------------

            homography, mask = self._compute_homography(
                kp_ref,
                kp_target,
                matches,
            )
            if homography is None:
               raise RuntimeError(
               "Homography computation failed."
               )

            # --------------------------------------
            # Alignment
            # --------------------------------------

            aligned = self._align_image(
                image,
                homography,
                golden_image,
            )

            # --------------------------------------
            # Difference Detection
            # --------------------------------------

            difference = self._compute_difference(
                golden_image,
                aligned,
            )

            elapsed = (
                time.perf_counter() - start
            )

            return self._build_result(

                image=image,

                aligned_image=aligned,

                homography=homography,

                mask=mask,

                keypoints_reference=kp_ref,

                keypoints_target=kp_target,

                matches=matches,

                difference=difference,

                processing_time=elapsed,

            )

        except Exception as error:

            result = GeometryResult()

            result.success = False

            result.processing_time = (
                time.perf_counter() - start
            )

            raise RuntimeError(
                f"Geometry processing failed: {error}"
            ) from error

    # ==========================================================
    # SUMMARY
    # ==========================================================

    def summary(self) -> None:
        """
        Display engine information.
        """

        print("=" * 60)

        print("GEOMETRY ENGINE")

        print("=" * 60)

        print(
            f"Feature Detector : "
            f"{self.feature_detector.__class__.__name__}"
        )

        print(
            f"Matcher          : "
            f"{self.matcher.__class__.__name__}"
        )

        print(
            f"Difference       : "
            f"{self.difference.__class__.__name__}"
        )

        print(
            f"Max Features     : "
            f"{self.config.max_features}"
        )

        print(
            f"Ratio Test       : "
            f"{self.config.good_match_ratio}"
        )

        print(
            f"RANSAC           : "
            f"{self.config.ransac_threshold}"
        )

        print("=" * 60)