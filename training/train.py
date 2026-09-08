"""
Training Launcher

Launch YOLO training.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from training.config import TrainingConfig
from training.trainer import YOLOTrainer


def main() -> None:
    """
    Launch YOLO training.
    """

    config = TrainingConfig()

    trainer = YOLOTrainer(
        config=config
    )

    trainer.summary()

    trainer.train()


if __name__ == "__main__":

    main()