"""We expose explainable prepared EEG tables for OpenNeuro ds001787."""

from .datasets import load_dataset, load_personal_calibration_split
from .types import DatasetBundle

__version__ = "0.1.0"
__all__ = [
    "DatasetBundle",
    "load_dataset",
    "load_personal_calibration_split",
    "__version__",
]
