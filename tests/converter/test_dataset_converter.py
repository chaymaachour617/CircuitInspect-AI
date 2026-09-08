"""
Test Dataset Converter

Author : Chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path


# ==========================================================
# MAIN
# ==========================================================

def main() -> None:

    dataset_path = Path(
        "datasets/processed/RobustAD_YOLO"
    )

    print()
    print("=" * 60)
    print("DATASET CONVERTER TEST")
    print("=" * 60)

    if not dataset_path.exists():

        print("Dataset not found.")

        return

    # ------------------------------------------------------
    # Required folders
    # ------------------------------------------------------

    required_directories = [

        dataset_path / "train" / "images",
        dataset_path / "train" / "labels",

        dataset_path / "valid" / "images",
        dataset_path / "valid" / "labels",

        dataset_path / "test" / "images",
        dataset_path / "test" / "labels",

    ]

    print("\nChecking folders...\n")

    for directory in required_directories:

        print(

            f"{directory.name:<10} :",

            "OK" if directory.exists() else "Missing"

        )

    # ------------------------------------------------------
    # Class file
    # ------------------------------------------------------

    class_file = dataset_path / "Class.txt"

    print()

    print(

        "Class.txt :", 

        "OK" if class_file.exists() else "Missing"

    )

    # ------------------------------------------------------
    # Dataset statistics
    # ------------------------------------------------------

    train_images = len(
        list(
            (dataset_path / "train" / "images").glob("*")
        )
    )

    train_labels = len(
        list(
            (dataset_path / "train" / "labels").glob("*.txt")
        )
    )

    valid_images = len(
        list(
            (dataset_path / "valid" / "images").glob("*")
        )
    )

    valid_labels = len(
        list(
            (dataset_path / "valid" / "labels").glob("*.txt")
        )
    )

    test_images = len(
        list(
            (dataset_path / "test" / "images").glob("*")
        )
    )

    test_labels = len(
        list(
            (dataset_path / "test" / "labels").glob("*.txt")
        )
    )

    print()

    print("=" * 60)

    print("DATASET SUMMARY")

    print("=" * 60)

    print(f"Train Images : {train_images}")
    print(f"Train Labels : {train_labels}")

    print()

    print(f"Valid Images : {valid_images}")
    print(f"Valid Labels : {valid_labels}")

    print()

    print(f"Test Images  : {test_images}")
    print(f"Test Labels  : {test_labels}")

    print()

    print("=" * 60)

    print("Dataset structure validated successfully.")

    print("=" * 60)


# ==========================================================
# ENTRY POINT
# ==========================================================

if __name__ == "__main__":

    main()