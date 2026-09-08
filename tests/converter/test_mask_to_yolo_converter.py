"""
Test MaskToYOLOConverter

Author : Chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path

from datasets.scripts.converter.mask_to_yolo_converter import (
    MaskToYOLOConverter,
)


# ==========================================================
# MAIN
# ==========================================================

def main() -> None:

    input_dataset = Path(
        "datasets/raw/RobustAD-PCB/PCB"
    )

    output_dataset = Path(
        "datasets/processed/RobustAD_YOLO"
    )

    print()
    print("=" * 60)
    print("MASK TO YOLO CONVERTER TEST")
    print("=" * 60)

    print(f"Input  : {input_dataset.resolve()}")
    print(f"Output : {output_dataset.resolve()}")

    if not input_dataset.exists():

        print("\nInput dataset not found.")

        return

    converter = MaskToYOLOConverter(

        input_dataset=input_dataset,

        output_dataset=output_dataset,

    )

    converter.convert()

    print()

    print("=" * 60)

    print("Test completed successfully.")

    print("=" * 60)


# ==========================================================
# ENTRY POINT
# ==========================================================

if __name__ == "__main__":

    main()