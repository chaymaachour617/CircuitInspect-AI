"""
Training Config Test

Author : Chayma Achour
Project : CircuitInspect AI
"""

from training.config import TrainingConfig


def main() -> None:
    """
    Test TrainingConfig.
    """

    print()
    print("=" * 60)
    print("TRAINING CONFIG TEST")
    print("=" * 60)

    config = TrainingConfig()

    print(f"Dataset YAML : {config.dataset_yaml}")
    print(f"Model        : {config.model}")
    print(f"Epochs       : {config.epochs}")
    print(f"Image Size   : {config.image_size}")
    print(f"Batch Size   : {config.batch_size}")
    print(f"Workers      : {config.workers}")
    print(f"Device       : {config.device}")
    print(f"Project      : {config.project}")

    print()

    config.validate()

    print("Configuration validated successfully.")

    print("=" * 60)


if __name__ == "__main__":

    main()