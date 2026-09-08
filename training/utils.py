"""
Training Utilities

Utility functions for the training module.

Author : Chayma Achour
Project : CircuitInspect AI
"""

from pathlib import Path
import platform
import torch


# ==========================================================
# DIRECTORIES
# ==========================================================

def create_directory(
    directory: str | Path,
) -> Path:
    """
    Create a directory if it does not exist.
    """

    directory = Path(directory)

    directory.mkdir(
        parents=True,
        exist_ok=True,
    )

    return directory


# ==========================================================
# MODEL
# ==========================================================

def check_model_exists(
    model_path: str | Path,
) -> bool:
    """
    Check whether a model exists.
    """

    return Path(model_path).exists()


# ==========================================================
# DEVICE
# ==========================================================

def get_device() -> str:
    """
    Return the best available device.
    """

    if torch.cuda.is_available():

        return "cuda"

    return "cpu"


# ==========================================================
# SYSTEM
# ==========================================================

def print_system_info() -> None:
    """
    Print system information.
    """

    print("=" * 60)

    print("SYSTEM INFORMATION")

    print("=" * 60)

    print(f"Operating System : {platform.system()}")

    print(f"Python Device    : {get_device()}")

    print(f"CUDA Available   : {torch.cuda.is_available()}")

    print(f"CUDA Devices     : {torch.cuda.device_count()}")

    print("=" * 60)