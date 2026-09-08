"""
Training Utils Test

Author : Chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path

from training.utils import (
    create_directory,
    check_model_exists,
    get_device,
    print_system_info,
)


def main() -> None:
    """
    Test training utility functions.
    """

    print()
    print("=" * 60)
    print("TRAINING UTILS TEST")
    print("=" * 60)

    # --------------------------------------------------
    # Create directory
    # --------------------------------------------------

    directory = create_directory(
        "models/test_directory"
    )

    print(f"Directory created : {directory.exists()}")

    # --------------------------------------------------
    # Check model
    # --------------------------------------------------

    model_exists = check_model_exists(
        Path("yolov8n.pt")
    )

    print(f"Model exists      : {model_exists}")

    # --------------------------------------------------
    # Device
    # --------------------------------------------------

    device = get_device()

    print(f"Detected device   : {device}")

    # --------------------------------------------------
    # System information
    # --------------------------------------------------

    print()

    print_system_info()

    print()

    print("=" * 60)
    print("Test completed successfully.")
    print("=" * 60)


if __name__ == "__main__":

    main()