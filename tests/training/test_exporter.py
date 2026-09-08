"""
Training Exporter Test

Author : Chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path

from training.exporter import ModelExporter


def main() -> None:
    """
    Test ModelExporter.
    """

    print()
    print("=" * 60)
    print("MODEL EXPORTER TEST")
    print("=" * 60)

    # --------------------------------------------------
    # Output directory
    # --------------------------------------------------

    exporter = ModelExporter(
        output_directory="models/exports"
    )

    exporter.summary()

    # --------------------------------------------------
    # Create dummy model
    # --------------------------------------------------

    source_model = Path(
        "models/test_model.pt"
    )

    source_model.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    source_model.touch(
        exist_ok=True
    )

    # --------------------------------------------------
    # Copy model
    # --------------------------------------------------

    destination = exporter.copy(
        source=source_model,
        destination_name="copied_model.pt",
    )

    print()

    print(f"Source      : {source_model}")

    print(f"Destination : {destination}")

    print(
        f"Copied      : {destination.exists()}"
    )

    print()

    print("=" * 60)
    print("Test completed successfully.")
    print("=" * 60)


if __name__ == "__main__":

    main()