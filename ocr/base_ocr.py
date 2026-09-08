"""
Base OCR

Abstract base class for all OCR engines.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from ocr.ocr_result import OCRResult


class BaseOCR(ABC):
    """
    Abstract base class for OCR engines.

    Every OCR implementation (PaddleOCR,
    EasyOCR, Tesseract...) must inherit
    from this class.
    """

    def __init__(
        self,
        language: str = "en",
        use_gpu: bool = False,
    ):
        """
        Parameters
        ----------
        language : str
            OCR language.

        use_gpu : bool
            Enable GPU acceleration.
        """

        self.language = language

        self.use_gpu = use_gpu

        self.engine = None

    # --------------------------------------------------
    # Engine
    # --------------------------------------------------

    @abstractmethod
    def load_engine(self):
        """
        Load OCR engine.
        """
        pass

    # --------------------------------------------------
    # OCR
    # --------------------------------------------------

    @abstractmethod
    def read(
        self,
        image,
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
        pass

    # --------------------------------------------------
    # Configuration
    # --------------------------------------------------

    def set_language(
        self,
        language: str,
    ):
        """
        Update OCR language.
        """

        self.language = language

    def get_language(self):

        return self.language

    # --------------------------------------------------

    def enable_gpu(self):

        self.use_gpu = True

    def disable_gpu(self):

        self.use_gpu = False

    # --------------------------------------------------
    # Information
    # --------------------------------------------------

    @property
    def is_loaded(self):

        return self.engine is not None

    def summary(self):

        print("=" * 60)

        print("OCR Engine Summary")

        print("=" * 60)

        print(
            f"Class      : {self.__class__.__name__}"
        )

        print(
            f"Language   : {self.language}"
        )

        print(
            f"GPU        : {self.use_gpu}"
        )

        print(
            f"Loaded     : {self.is_loaded}"
        )

        print("=" * 60)

    def __str__(self):

        return (

            f"{self.__class__.__name__}("

            f"language='{self.language}', "

            f"gpu={self.use_gpu}"

            f")"

        )