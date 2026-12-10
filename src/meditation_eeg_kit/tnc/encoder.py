"""We expose a non-operational TNC encoder interface with explicit failures."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
import pandas as pd
from numpy.typing import NDArray

from .config import TNCConfig
from .exceptions import TNCNotImplementedError

MESSAGE = (
    "TNC is a placeholder in this release. Training, checkpoint loading "
    "and embedding inference are not implemented. No features were generated."
)


class TNCEncoder:
    """We reserve a future encoder API without requiring PyTorch or a GPU.

    Notes:
        Configuration and proposed feature names are available. Training
        and inference always raise TNCNotImplementedError. Future encoders
        must record the identities and time intervals used during fitting.
    """

    def __init__(self, config: TNCConfig | None = None) -> None:
        """We retain a proposed configuration without initializing a model.

        Args:
            config: Optional immutable encoder settings.

        Returns:
            None. We store settings only.
        """
        self.config = config if config is not None else TNCConfig()

    def fit(
        self,
        samples: NDArray[np.float64],
        *,
        validation_groups: Sequence[str],
    ) -> TNCEncoder:
        """We reserve training on explicitly supplied training identities.

        Args:
            samples: Planned interval-by-channel-by-time training array.
            validation_groups: Identity-group identifier for every interval.

        Returns:
            A fitted encoder in a future implementation.

        Raises:
            TNCNotImplementedError: Always. This release cannot train TNC.
        """
        raise TNCNotImplementedError(MESSAGE)

    def transform(self, samples: NDArray[np.float64]) -> pd.DataFrame:
        """We reserve embedding inference without manufacturing measurements.

        Args:
            samples: Planned interval-by-channel-by-time inference array.

        Returns:
            Per-interval embedding summaries in a future implementation.

        Raises:
            TNCNotImplementedError: Always. This release has no inference.
        """
        raise TNCNotImplementedError(MESSAGE)

    def get_feature_names_out(self) -> list[str]:
        """We describe proposed temporal mean and deviation feature names.

        Returns:
            Two names per configured latent coordinate. No measured values.

        Notes:
            These names describe the intended schema only. Latent
            coordinates are not directly named physiological effects.
        """
        return [
            f"tnc_{statistic}_{index:02d}"
            for statistic in ("mean", "std")
            for index in range(self.config.embedding_dimension)
        ]
