"""We describe the planned temporal neighborhood coding representation."""

from dataclasses import dataclass


@dataclass(frozen=True)
class TNCConfig:
    """We store proposed representation settings without training an encoder.

    Attributes:
        sample_rate_hz: Samples per second expected by the future encoder.
        window_seconds: Length of each short EEG encoding window.
        embedding_dimension: Number of planned learned coordinates.
        random_seed: Proposed reproducibility seed.

    Notes:
        TNC means temporal neighborhood coding. These settings describe an
        interface only. They do not assert validated model hyperparameters.
    """

    sample_rate_hz: float = 128.0
    window_seconds: float = 2.0
    embedding_dimension: int = 16
    random_seed: int = 670

    def __post_init__(self) -> None:
        """We reject nonpositive rates, durations and dimensions.

        Returns:
            None. We validate the immutable configuration.
        """
        if self.sample_rate_hz <= 0 or self.window_seconds <= 0:
            raise ValueError("Sample rate and window length must be positive.")
        if self.embedding_dimension < 1:
            raise ValueError("Embedding dimension must be positive.")
