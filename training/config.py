"""
Training Configuration

Central configuration for YOLO training.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class TrainingConfig:
    """
    YOLO training configuration.
    """

    # ==========================================================
    # Dataset
    # ==========================================================

    dataset_yaml: Path = Path(
        "datasets/processed/RobustAD_YOLO/data.yaml"
    )

    # ==========================================================
    # Model
    # ==========================================================

    model: str = "yolov8n.pt"

    # ==========================================================
    # Training
    # ==========================================================

    epochs: int = 100

    image_size: int = 640

    batch_size: int = 16

    workers: int = 2

    device: str = 0

    # ==========================================================
    # Outputs
    # ==========================================================

    project: Path = Path(
        "models/checkpoints"
    )

    experiment_name: str = "robustad_yolov8n"

    save: bool = True

    save_period: int = -1

    exist_ok: bool = True

    verbose: bool = True

    # ==========================================================
    # Validation
    # ==========================================================

    def validate(self) -> None:

        if not self.dataset_yaml.exists():
            raise FileNotFoundError(
                f"Dataset not found: {self.dataset_yaml}"
            )

        if self.epochs <= 0:
            raise ValueError(
                "epochs must be > 0."
            )

        if self.batch_size <= 0:
            raise ValueError(
                "batch_size must be > 0."
            )

        if self.image_size <= 0:
            raise ValueError(
                "image_size must be > 0."
            )