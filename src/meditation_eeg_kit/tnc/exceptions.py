"""We identify intentional TNC placeholders rather than model failures."""


class TNCNotImplementedError(NotImplementedError):
    """We identify the unavailable TNC training and inference backend."""
