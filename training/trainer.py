"""
YOLO Trainer

Train a YOLO model using Ultralytics.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path

from ultralytics import YOLO

from training.config import TrainingConfig


class YOLOTrainer:
    """
    YOLO training engine.
    """

    def __init__(
        self,
        config: TrainingConfig,
    ) -> None:
        """
        Initialize trainer.
        """

        self.config = config

        self.config.validate()

        self.model = YOLO(
            self.config.model
        )

    # ==========================================================
    # TRAIN
    # ==========================================================

    def train(self):
        """
        Launch YOLO training.
        """

        print("\nStarting YOLO training...\n")

        results = self.model.train(

            # Dataset
            data=str(
                self.config.dataset_yaml
            ),

            # Training
            epochs=self.config.epochs,

            imgsz=self.config.image_size,

            batch=self.config.batch_size,

            workers=self.config.workers,

            device=self.config.device,

            # Outputs
            project=str(
                self.config.project
            ),

            name=self.config.experiment_name,

            exist_ok=self.config.exist_ok,

            save=self.config.save,

            save_period=self.config.save_period,

            verbose=self.config.verbose,

            # Recommended options
            pretrained=True,

            optimizer="auto",

            patience=20,

            cache=True,

            val=True,

            plots=True,

            amp=True,

            deterministic=True,

            seed=42,
        )

        print("\nTraining finished successfully.")

        return results

    # ==========================================================
    # VALIDATION
    # ==========================================================

    def validate(self):
        """
        Run validation.
        """

        return self.model.val()

    # ==========================================================
    # EXPORT
    # ==========================================================

    def export(
        self,
        format: str = "onnx",
    ):
        """
        Export trained model.
        """

        return self.model.export(
            format=format
        )

    # ==========================================================
    # INFORMATION
    # ==========================================================

    @property
    def model_name(self) -> str:
        """
        Return model filename.
        """

        return Path(
            self.config.model
        ).name

    # ==========================================================
    # SUMMARY
    # ==========================================================

    def summary(self):

        print("=" * 60)

        print("YOLO TRAINER")

        print("=" * 60)

        print(f"Model          : {self.model_name}")

        print(f"Dataset        : {self.config.dataset_yaml}")

        print(f"Epochs         : {self.config.epochs}")

        print(f"Image Size     : {self.config.image_size}")

        print(f"Batch Size     : {self.config.batch_size}")

        print(f"Workers        : {self.config.workers}")

        print(f"Device         : {self.config.device}")

        print(f"Project        : {self.config.project}")

        print(f"Experiment     : {self.config.experiment_name}")

        print("=" * 60)