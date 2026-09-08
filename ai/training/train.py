from pathlib import Path

from ai.training.config import TrainingConfig
from ai.training.yolo_trainer import YOLOTrainer


def main():

    config = TrainingConfig(
        dataset_yaml=Path(
            "datasets/processed/DeepPCB_YOLO/data.yaml"
        )
    )

    trainer = YOLOTrainer(config)

    trainer.train()

    trainer.save_model()


if __name__ == "__main__":
    main()