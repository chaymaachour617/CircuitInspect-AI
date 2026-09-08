"""
OCR Converter

Convert OCR results into structured business data.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

import re

from typing import Dict, List

from ocr.ocr_result import OCRResult


class OCRConverter:
    """
    Convert OCRResult into structured information.
    """

    COMPONENT_PATTERN = re.compile(
        r"^(R|C|U|D|L|Q|J|TP)\d+$",
        re.IGNORECASE,
    )

    def __init__(self):
        pass

    # --------------------------------------------------
    # Public API
    # --------------------------------------------------

    def convert(
        self,
        result: OCRResult,
    ) -> Dict:

        return {

            "texts": self.get_all_texts(result),

            "components": self.extract_components(result),

            "serial_numbers": self.extract_serial_numbers(result),

            "revisions": self.extract_revisions(result),

        }

    # --------------------------------------------------
    # Extraction
    # --------------------------------------------------

    def get_all_texts(
        self,
        result: OCRResult,
    ) -> List[str]:

        return [

            text.text

            for text in result.texts

        ]

    def extract_components(
        self,
        result: OCRResult,
    ) -> List[str]:

        components = []

        for text in result.texts:

            value = text.text.strip()

            if self.COMPONENT_PATTERN.match(value):

                components.append(value)

        return components

    def extract_serial_numbers(
        self,
        result: OCRResult,
    ) -> List[str]:

        serials = []

        for text in result.texts:

            value = text.text.upper()

            if (

                value.startswith("SN")

                or

                value.startswith("SERIAL")

            ):

                serials.append(text.text)

        return serials

    def extract_revisions(
        self,
        result: OCRResult,
    ) -> List[str]:

        revisions = []

        for text in result.texts:

            value = text.text.upper()

            if "REV" in value:

                revisions.append(text.text)

        return revisions
        