from abc import ABC, abstractmethod

import cv2
import numpy as np

from geometry.config import GeometryConfig


class FeatureDetector(ABC):
    """
    Base class for all feature detectors.
    """

    @abstractmethod
    def detect(
        self,
        image: np.ndarray,
    ):
        """
        Detect keypoints and descriptors.

        Parameters
        ----------
        image : np.ndarray
            Input image.

        Returns
        -------
        tuple
            (keypoints, descriptors)
        """
        pass


class ORBFeatureDetector(FeatureDetector):
    """
    ORB Feature Detector.
    """

    def __init__(
        self,
        config: GeometryConfig,
    ):

        self.config = config

        self.detector = cv2.ORB_create(
            nfeatures=self.config.max_features
        )

    def detect(
        self,
        image: np.ndarray,
    ):
        """
        Detect ORB features.

        Parameters
        ----------
        image : np.ndarray

        Returns
        -------
        tuple
            (keypoints, descriptors)
        """

        if image is None:
            raise ValueError(
                "Input image cannot be None."
            )

        if not isinstance(image, np.ndarray):
            raise TypeError(
                "Input image must be a numpy array."
            )

        keypoints, descriptors = (
            self.detector.detectAndCompute(
                image,
                None,
            )
        )

        return keypoints, descriptors