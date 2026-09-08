"""
Test YAML Generator

Author : Chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path

from datasets.scripts.converter.yaml_generator import (
    YAMLGenerator,
)


# ==========================================================
# MAIN
# ==========================================================

def main() -> None:
    """
    Test the YAML generator.
    """

    dataset_path = Path(
        "datasets/processed/RobustAD_YOLO"
    )

    print()
    print("=" * 60)
    print("YAML GENERATOR TEST")
    print("=" * 60)

    if not dataset_path.exists():

        print("Dataset not found.")

        return

    generator = YAMLGenerator(
        dataset_path
    )

    yaml_file = generator.generate()

    print()

    print(f"Generated : {yaml_file}")

    print()

    if yaml_file.exists():

        print("data.yaml successfully created.")

    else:

        print("Failed to create data.yaml.")

    print()

    print("=" * 60)
    print("Test completed successfully.")
    print("=" * 60)


# ==========================================================
# ENTRY POINT
# ==========================================================

if __name__ == "__main__":

    main()