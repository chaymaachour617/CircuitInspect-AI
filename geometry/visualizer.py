"""
Geometry Visualization Module

Provides visualization utilities for:
- ORB keypoints
- Feature matches
- Future homography visualization

Author : Oumaima Achour
Project : CircuitInspect AI
"""

import cv2
import matplotlib.pyplot as plt


class GeometryVisualizer:
    """
    Utility class for visualizing geometric features.
    """

    @staticmethod
    def draw_keypoints(image, keypoints):
        """
        Draw ORB keypoints on an image.

        Parameters
        ----------
        image : numpy.ndarray
            Input RGB image.

        keypoints : list
            List of OpenCV KeyPoint objects.

        Returns
        -------
        numpy.ndarray
            Image with keypoints drawn.
        """

        output = cv2.drawKeypoints(
            image=image,
            keypoints=keypoints,
            outImage=None,
            color=(0, 255, 0),
            flags=cv2.DRAW_MATCHES_FLAGS_DEFAULT
        )

        return output

    @staticmethod
    def show(image, title="Image", figsize=(10, 10)):
        """
        Display an image using matplotlib.

        Parameters
        ----------
        image : numpy.ndarray
            RGB image.

        title : str
            Figure title.

        figsize : tuple
            Figure size.
        """

        plt.figure(figsize=figsize)
        plt.imshow(image)
        plt.title(title)
        plt.axis("off")
        plt.tight_layout()
        plt.show()

    @staticmethod
    def draw_matches(
        image1,
        keypoints1,
        image2,
        keypoints2,
        matches,
        max_matches=50
    ):
        """
        Draw feature matches between two images.

        Parameters
        ----------
        image1 : ndarray
        keypoints1 : list

        image2 : ndarray
        keypoints2 : list

        matches : list
            List of OpenCV DMatch.

        max_matches : int
            Maximum number of matches to display.

        Returns
        -------
        ndarray
            Visualization image.
        """

        output = cv2.drawMatches(
            image1,
            keypoints1,
            image2,
            keypoints2,
            matches[:max_matches],
            None,
            flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS
        )

        return output