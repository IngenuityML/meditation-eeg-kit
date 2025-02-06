"""We guard alignment, target validity and separation of predictor metadata."""

from pathlib import Path

import pandas as pd
import pytest

from meditation_eeg_kit import load_dataset
from meditation_eeg_kit.exceptions import DatasetValidationError


@pytest.fixture
def prepared(tmp_path: Path) -> Path:
    """We write shuffled labels to exercise identifier-based alignment.

    Args:
        tmp_path: Isolated pytest directory.

    Returns:
        Path containing a minimal prepared bundle.
    """
    pd.DataFrame(
        {
            "probe_id": ["a", "b"],
            "Fz__theta": [0.1, 0.2],
            "Cz__alpha": [0.3, 0.4],
        }
    ).to_csv(tmp_path / "predictors.csv", index=False)
    pd.DataFrame({"probe_id": ["b", "a"], "target": [1, 0]}).to_csv(
        tmp_path / "labels.csv", index=False
    )
    pd.DataFrame(
        {"probe_id": ["a", "b"], "participant_id": ["p1", "p2"]}
    ).to_csv(tmp_path / "metadata.csv", index=False)
    return tmp_path


def test_alignment(prepared: Path) -> None:
    """We align labels and preserve metadata outside the predictor matrix.

    Args:
        prepared: Minimal prepared bundle.

    Returns:
        None. We assert public column naming and aligned outcomes.
    """
    dataset = load_dataset(prepared)
    assert dataset.target.tolist() == [0, 1]
    assert dataset.feature_names == [
        "fz_theta_log_power",
        "cz_alpha_log_power",
    ]
    assert "participant_id" not in dataset.data


def test_duplicate_identifiers(prepared: Path) -> None:
    """We reject duplicate probes before joining labels.

    Args:
        prepared: Minimal prepared bundle.

    Returns:
        None. We assert a clear validation failure.
    """
    table = pd.read_csv(prepared / "labels.csv")
    table["probe_id"] = "a"
    table.to_csv(prepared / "labels.csv", index=False)
    with pytest.raises(DatasetValidationError):
        load_dataset(prepared)


def test_metadata_leakage(prepared: Path) -> None:
    """We reject unknown predictors rather than silently training on metadata.

    Args:
        prepared: Minimal prepared bundle.

    Returns:
        None. We assert unknown predictor rejection.
    """
    table = pd.read_csv(prepared / "predictors.csv")
    table["target"] = [0, 1]
    table.to_csv(prepared / "predictors.csv", index=False)
    with pytest.raises(DatasetValidationError):
        load_dataset(prepared)
