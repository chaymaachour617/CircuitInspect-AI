from dataclasses import dataclass
from pathlib import Path


@dataclass
class TrainingConfig:
    """
    Configuration used to train an object detection model.
    """

    # Dataset
    dataset_yaml: Path

    # Model
    model_name: str = "yolov8n.pt"

    # Training
    epochs: int = 50
    batch_size: int = 8
    image_size: int = 640

    # Optimization
    learning_rate: float = 0.01

    # Hardware
    device: str = "auto"

    # Output
    project: str = "runs/train"
    experiment_name: str = "pcb_defect_detection_v1"