from abc import ABC, abstractmethod

from ai.training.config import TrainingConfig


class Trainer(ABC):
    """
    Base class for every training engine.
    """

    def __init__(

        self,

        config: TrainingConfig

    ):

        self.config = config

    @abstractmethod
    def train(self):

        """
        Train the model.
        """

        pass

    @abstractmethod
    def evaluate(self):

        """
        Evaluate the model.
        """

        pass

    @abstractmethod
    def export(self):

        """
        Export the trained model.
        """

        pass