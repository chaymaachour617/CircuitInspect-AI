"""
Geometry Service

High-level service responsible for PCB geometric alignment.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

import numpy as np

from geometry.config import GeometryConfig
from geometry.geometry_engine import GeometryEngine
from geometry.geometry_result import GeometryResult


class GeometryService:
    """
    High-level Geometry Service.

    This service wraps GeometryEngine and exposes
    a simple interface for the application.
    """

    def __init__(
        self,
        config: GeometryConfig | None = None,
    ) -> None:
        """
        Initialize Geometry Service.
        """

        self.engine = GeometryEngine(
            config=config
        )

    # ==========================================================
    # PROCESS
    # ==========================================================

    def process(
        self,
        image: np.ndarray,
        golden_image: np.ndarray,
    ) -> GeometryResult:
        """
        Execute the complete geometry pipeline.

        Parameters
        ----------
        image : ndarray

        golden_image : ndarray

        Returns
        -------
        GeometryResult
        """

        return self.engine.process(

            image=image,

            golden_image=golden_image,

        )

    # ==========================================================
    # INFORMATION
    # ==========================================================

    @property
    def is_ready(self) -> bool:
        """
        Returns whether the geometry engine is ready.
        """

        return self.engine is not None

    def summary(self) -> None:
        """
        Display service information.
        """

        print("=" * 60)

        print("GEOMETRY SERVICE")

        print("=" * 60)

        self.engine.summary()