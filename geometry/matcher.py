"""
Geometry Feature Matcher

Industrial ORB feature matcher.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

import cv2


class GeometryMatcher:
    """
    Industrial Feature Matcher.

    Responsibilities
    ----------------
    - KNN Matching
    - Lowe Ratio Test
    - Match sorting
    - Best match selection
    """

    def __init__(
        self,
        ratio: float = 0.75,
        cross_check: bool = False,
    ) -> None:
        """
        Parameters
        ----------
        ratio : float
            Lowe ratio threshold.

        cross_check : bool
            Enable BFMatcher cross check.
        """

        if not 0.0 < ratio < 1.0:

            raise ValueError(
                "Ratio must be between 0 and 1."
            )

        self.ratio = ratio

        self.matcher = cv2.BFMatcher(

            cv2.NORM_HAMMING,

            crossCheck=cross_check,

        )

    # ==========================================================
    # MATCHING
    # ==========================================================

    def knn_match(
        self,
        descriptors1,
        descriptors2,
        k: int = 2,
    ):
        """
        Perform KNN matching.
        """

        if descriptors1 is None:

            return []

        if descriptors2 is None:

            return []

        if len(descriptors1) < 2:

            return []

        if len(descriptors2) < 2:

            return []

        return self.matcher.knnMatch(

            descriptors1,

            descriptors2,

            k=k,

        )

    # ==========================================================
    # LOWE RATIO TEST
    # ==========================================================

    def ratio_test(
        self,
        knn_matches,
    ):
        """
        Apply Lowe Ratio Test.
        """

        good_matches = []

        for pair in knn_matches:

            if len(pair) != 2:

                continue

            first, second = pair

            if first.distance < self.ratio * second.distance:

                good_matches.append(first)

        good_matches.sort(

            key=lambda match: match.distance

        )

        return good_matches

    # ==========================================================
    # COMPLETE PIPELINE
    # ==========================================================

    def match(
        self,
        descriptors1,
        descriptors2,
    ):
        """
        Complete matching pipeline.
        """

        knn_matches = self.knn_match(

            descriptors1,

            descriptors2,

        )

        return self.ratio_test(

            knn_matches

        )

    # ==========================================================
    # UTILITIES
    # ==========================================================

    @staticmethod
    def get_best_matches(
        matches,
        max_matches: int = 100,
    ):
        """
        Keep the N best matches.
        """

        return matches[:max_matches]

    @staticmethod
    def average_distance(
        matches,
    ) -> float:
        """
        Average descriptor distance.
        """

        if not matches:

            return 0.0

        return (

            sum(

                match.distance

                for match in matches

            )

            / len(matches)

        )

    @staticmethod
    def statistics(
        matches,
    ) -> dict:
        """
        Return matching statistics.
        """

        return {

            "matches": len(matches),

            "average_distance":
                GeometryMatcher.average_distance(matches),

        }

    @staticmethod
    def print_statistics(
        matches,
    ) -> None:
        """
        Display matching statistics.
        """

        stats = GeometryMatcher.statistics(
            matches
        )

        print("=" * 60)

        print("GEOMETRY MATCHER")

        print("=" * 60)

        print(

            f"Good Matches      : "

            f"{stats['matches']}"

        )

        print(

            f"Average Distance  : "

            f"{stats['average_distance']:.2f}"

        )

        print("=" * 60)