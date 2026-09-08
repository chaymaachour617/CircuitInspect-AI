"""
DeepPCB Converter Integration Test

Author : Chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path

from datasets.scripts.converter.deep_pcb_converter import (
    DeepPCBConverter,
)


def main() -> None:

    print()
    print("=" * 60)
    print("DEEPPCB CONVERTER INTEGRATION TEST")
    print("=" * 60)

    # --------------------------------------------------
    # Dataset paths
    # --------------------------------------------------

    input_dataset = Path(
        "datasets/raw/DeepPCB"
    )

    output_dataset = Path(
        "datasets/processed/test_dataset"
    )

    # --------------------------------------------------
    # Converter
    # --------------------------------------------------

    converter = DeepPCBConverter(

        input_dataset=input_dataset,

        output_dataset=output_dataset,

    )

    converter.convert()

    # --------------------------------------------------
    # Check output folders
    # --------------------------------------------------

    expected_directories = [

        output_dataset / "train" / "images",
        output_dataset / "train" / "labels",

        output_dataset / "valid" / "images",
        output_dataset / "valid" / "labels",

        output_dataset / "test" / "images",
        output_dataset / "test" / "labels",

    ]

    print()

    print("Checking generated directories...")

    for directory in expected_directories:

        assert directory.exists(), (

            f"Missing directory : {directory}"

        )

        print(f"✓ {directory}")

    # --------------------------------------------------
    # Check converted labels
    # --------------------------------------------------

    label_files = list(

        (output_dataset / "train" / "labels").glob("*.txt")

    )

    assert len(label_files) > 0, (

        "No converted labels found."

    )

    print()

    print(

        f"✓ {len(label_files)} label files generated."

    )

    # --------------------------------------------------
    # Finished
    # --------------------------------------------------

    print()

    print("=" * 60)

    print("All tests passed successfully!")

    print("=" * 60)


if __name__ == "__main__":

    main()