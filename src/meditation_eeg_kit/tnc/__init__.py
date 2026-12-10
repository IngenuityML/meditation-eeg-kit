"""We reserve explicit placeholder interfaces for temporal coding."""

from .config import TNCConfig
from .encoder import TNCEncoder
from .exceptions import TNCNotImplementedError

TNC_IMPLEMENTED = False

__all__ = [
    "TNCConfig",
    "TNCEncoder",
    "TNCNotImplementedError",
    "TNC_IMPLEMENTED",
]
