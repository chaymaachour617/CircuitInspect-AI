"""
Model Exporter

Manage trained YOLO model files.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path
import shutil


class ModelExporter:
    """
    Manage trained model files.
    """

    def __init__(
        self,
        output_directory: str | Path,
    ) -> None:

        self.output_directory = Path(
            output_directory
        )

        self.output_directory.mkdir(
            parents=True,
            exist_ok=True,
        )

    # ==========================================================
    # COPY MODEL
    # ==========================================================

    def copy(
        self,
        source: str | Path,
        destination_name: str,
    ) -> Path:

        source = Path(source)

        if not source.exists():

            raise FileNotFoundError(
                f"Model not found: {source}"
            )

        destination = (
            self.output_directory
            / destination_name
        )

        shutil.copy2(
            source,
            destination,
        )

        return destination

    # ==========================================================
    # SUMMARY
    # ==========================================================

    def summary(self):

        print("=" * 60)

        print("MODEL EXPORTER")

        print("=" * 60)

        print(
            f"Output Folder : "
            f"{self.output_directory}"
        )

        print("=" * 60)