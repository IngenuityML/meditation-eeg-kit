"""We distinguish invalid prepared data from ordinary file-access errors."""


class DatasetValidationError(ValueError):
    """We report a prepared bundle that violates its declared contract."""
