"""
YOLO Evaluator

Evaluate a trained YOLO model.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path

from ultralytics import YOLO

from training.config import TrainingConfig


class YOLOEvaluator:
    """
    Evaluate a trained YOLO model.
    """

    def __init__(
        self,
        model_path: str | Path,
        config: TrainingConfig,
    ) -> None:

        self.model_path = Path(model_path)

        self.config = config

        self.model = YOLO(
            str(self.model_path)
        )

    # ==========================================================
    # EVALUATE
    # ==========================================================

    def evaluate(self):

        """
        Evaluate the trained model.
        """

        results = self.model.val(

            data=str(
                self.config.dataset_yaml
            ),

            imgsz=self.config.image_size,

            batch=self.config.batch_size,

            device=self.config.device,
        )

        return results

    # ==========================================================
    # SUMMARY
    # ==========================================================

    def summary(self):

        print("=" * 60)

        print("YOLO EVALUATOR")

        print("=" * 60)

        print(f"Model      : {self.model_path}")

        print(f"Dataset    : {self.config.dataset_yaml}")

        print(f"Image Size : {self.config.image_size}")

        print(f"Batch Size : {self.config.batch_size}")

        print(f"Device     : {self.config.device}")

        print("=" * 60)