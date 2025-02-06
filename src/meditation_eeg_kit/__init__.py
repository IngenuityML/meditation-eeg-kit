"""We expose explainable prepared EEG tables for OpenNeuro ds001787."""

from .datasets import load_dataset
from .types import DatasetBundle

__version__ = "0.1.0.dev0"
__all__ = ["DatasetBundle", "load_dataset", "__version__"]
