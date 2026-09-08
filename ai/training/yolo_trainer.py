from pathlib import Path

from ultralytics import YOLO

from ai.training.trainer import Trainer
from ai.training.config import TrainingConfig


class YOLOTrainer(Trainer):

    def __init__(
        self,
        config: TrainingConfig
    ):

        super().__init__(config)

        self.model = YOLO(config.model_name)

    def _prepare_training(self):

        """
        Validate training configuration.
        """

        if not self.config.dataset_yaml.exists():

            raise FileNotFoundError(

                f"Dataset YAML not found : {self.config.dataset_yaml}"

            )

        Path(self.config.project).mkdir(

            parents=True,

            exist_ok=True

        )

    def train(self):

        self._prepare_training()

        print("Starting YOLO training...")

        results = self.model.train(

            data=str(self.config.dataset_yaml),

            epochs=self.config.epochs,

            imgsz=self.config.image_size,

            batch=self.config.batch_size,

            lr0=self.config.learning_rate,

            project=self.config.project,

            name=self.config.experiment_name,

            device=self.config.device

        )

        return results

    def save_model(self):

        print("Training completed successfully.")