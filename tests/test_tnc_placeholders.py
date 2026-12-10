"""We ensure TNC placeholders cannot silently produce fake measurements."""

import numpy as np
import pytest

from meditation_eeg_kit.tnc import (
    TNC_IMPLEMENTED,
    TNCConfig,
    TNCEncoder,
    TNCNotImplementedError,
)


def test_schema_only() -> None:
    """We expose planning metadata while marking the backend unavailable.

    Returns:
        None. We assert the default proposed schema contains 32 names.
    """
    assert TNC_IMPLEMENTED is False
    encoder = TNCEncoder()
    assert len(encoder.get_feature_names_out()) == 32
    assert encoder.get_feature_names_out()[0] == "tnc_mean_00"


def test_training_fails_explicitly() -> None:
    """We prevent a dummy training call from looking successful.

    Returns:
        None. We assert training reports its unimplemented status.
    """
    samples = np.zeros((1, 64, 256))
    with pytest.raises(TNCNotImplementedError, match="placeholder"):
        TNCEncoder().fit(samples, validation_groups=["participant-001"])


def test_inference_fails_explicitly() -> None:
    """We prevent a dummy inference call from returning fabricated features.

    Returns:
        None. We assert inference fails with an actionable message.
    """
    with pytest.raises(TNCNotImplementedError, match="No features"):
        TNCEncoder().transform(np.zeros((1, 64, 256)))


def test_config_dimension() -> None:
    """We reject a representation schema with no coordinates.

    Returns:
        None. We assert configuration validation.
    """
    with pytest.raises(ValueError):
        TNCConfig(embedding_dimension=0)
