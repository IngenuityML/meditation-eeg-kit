"""We load validated prepared ds001787 tables without processing raw EEG."""

import re
from importlib.resources import files
from importlib.resources.abc import Traversable
from pathlib import Path

import numpy as np
import pandas as pd

from .constants import EXPECTED_CHANNELS
from .exceptions import DatasetValidationError
from .types import DatasetBundle


def read_table(path: Path | Traversable) -> pd.DataFrame:
    """We require unique nonmissing probe identifiers in a prepared table.

    Args:
        path: Prepared CSV file or package resource to read.

    Returns:
        Table indexed by its original probe identifiers.
    """
    if isinstance(path, Path):
        table = pd.read_csv(path)
    else:
        with path.open("rb") as stream:
            table = pd.read_csv(stream)
    if "probe_id" not in table or table.probe_id.isna().any():
        raise DatasetValidationError(f"Missing probe identifiers: {path.name}")
    if table.probe_id.duplicated().any():
        raise DatasetValidationError(
            f"Duplicate probe identifiers: {path.name}"
        )
    return table.set_index("probe_id")


def describe_feature(source: str) -> dict[str, str]:
    """We map verified source names to readable measurement definitions.

    Args:
        source: Electrode-band or anatomical-region source column name.

    Returns:
        Public name, source name, location, band, definition and units.
    """
    match = re.fullmatch(r"([A-Za-z]+\d*|[A-Za-z]+z)__(theta|alpha)", source)
    regions = {
        "midline_theta": ("Fz,FCz", "theta"),
        "sensorimotor_alpha": ("C3,Cz,C4", "alpha"),
    }
    if match:
        location, band = match.groups()
        if location not in EXPECTED_CHANNELS:
            raise DatasetValidationError(f"Unknown EEG channel: {location}")
        name = f"{location.lower()}_{band}_log_power"
    elif source in regions:
        location, band = regions[source]
        name = f"{source}_log_power"
    else:
        raise DatasetValidationError(f"Unknown predictor: {source}")
    frequencies = "4-7 Hz" if band == "theta" else "9-11 Hz"
    return {
        "feature": name,
        "source_feature": source,
        "channels": location,
        "band": band,
        "frequency_range": frequencies,
        "description": "Log10 mean Morlet power in the pre-probe interval",
        "unit": "log10 wavelet power in uV^2",
    }


def load_dataset(
    prepared_path: str | Path | None = None,
    *,
    feature_set: str = "electrodes",
) -> DatasetBundle:
    """We expose an instructor-prepared bundle as explainable student tables.

    Args:
        prepared_path: Optional directory with predictor, label and metadata
            CSVs. When omitted, we load the prepared ds001787 data included
            in the package.
        feature_set: Electrode bands, alpha only, or anatomical_regions.

    Returns:
        Validated predictors, aligned labels, metadata and definitions.

    Raises:
        DatasetValidationError: Identifiers, outcomes or features are invalid.
        ValueError: The requested feature set is unsupported.

    Notes:
        This loader does not establish that upstream scientific processing
        was correct. Provenance verification and versioned raw processing
        remain to be implemented. No scaling or feature selection is fitted.
    """
    if feature_set not in ["electrodes", "alpha", "anatomical_regions"]:
        raise ValueError(f"Unsupported feature set: {feature_set}")
    if prepared_path is None:
        resource_path = files("meditation_eeg_kit").joinpath(
            "data/ds001787/v2"
        )
        return _load_dataset_directory(resource_path, feature_set)
    return _load_dataset_directory(Path(prepared_path), feature_set)


def _load_dataset_directory(
    root: Path | Traversable, feature_set: str
) -> DatasetBundle:
    """We validate and assemble the prepared CSV tables from one directory.

    Args:
        root: Directory containing the three prepared CSV tables.
        feature_set: Requested named predictor group.

    Returns:
        Validated predictors, labels, metadata and feature definitions.
    """
    predictors = read_table(root / "predictors.csv")
    labels = read_table(root / "labels.csv")
    metadata = read_table(root / "metadata.csv")
    if set(labels.columns) != {"target"}:
        raise DatasetValidationError("Labels must contain only target.")
    for table in [labels, metadata]:
        if set(table.index) != set(predictors.index):
            raise DatasetValidationError(
                "Prepared tables have different probes."
            )
    definitions = pd.DataFrame([describe_feature(name) for name in predictors])
    if definitions.empty or definitions.feature.duplicated().any():
        raise DatasetValidationError(
            "Missing or duplicate predictor definitions."
        )
    values = predictors.apply(pd.to_numeric, errors="raise")
    if not np.isfinite(values.to_numpy()).all():
        raise DatasetValidationError("Predictors must be finite.")
    target = labels.loc[predictors.index, "target"]
    if target.isna().any() or not target.isin([0, 1]).all():
        raise DatasetValidationError("Target must contain only zero and one.")
    regions = ["midline_theta", "sensorimotor_alpha"]
    if feature_set == "anatomical_regions":
        columns = [name for name in regions if name in predictors]
        if len(columns) != 2:
            raise DatasetValidationError(
                "Both anatomical features are required."
            )
    else:
        columns = [name for name in predictors if "__" in name]
        if feature_set == "alpha":
            columns = [name for name in columns if name.endswith("__alpha")]
    if not columns:
        raise DatasetValidationError("Requested feature set is empty.")
    dictionary = (
        definitions.set_index("source_feature").loc[columns].reset_index()
    )
    renamed = dict(
        zip(dictionary.source_feature, dictionary.feature, strict=True)
    )
    return DatasetBundle(
        data=values[columns].rename(columns=renamed),
        target=target.astype(int),
        metadata=metadata.loc[predictors.index].copy(),
        feature_dictionary=dictionary,
        description="OpenNeuro ds001787 self-reported state dominance.",
    )


def load_personal_calibration_split(
    bundle: DatasetBundle,
) -> pd.DataFrame:
    """We return the versioned chronological 287/133 evaluation assignment.

    Args:
        bundle: Prepared package data whose probe identifiers are to be split.

    Returns:
        Table indexed by probe ID with `split` and `validation_group` columns.

    Raises:
        DatasetValidationError: The assignment does not match this dataset.

    Notes:
        We keep all rows from each identity in chronological personal
        calibration. The first 287 assigned rows train per-identity models.
        The later 133 rows form the fixed held-out benchmark. This historical
        benchmark is provided to reproduce the project result. It is not a
        general-purpose split recommendation.
    """
    resource = files("meditation_eeg_kit").joinpath(
        "data/ds001787/v2/personal_calibration_split.csv"
    )
    with resource.open("rb") as stream:
        assignments = pd.read_csv(stream).set_index("probe_id")
    if assignments.index.has_duplicates:
        raise DatasetValidationError("Split assignment has duplicate probes.")
    if not assignments.index.isin(bundle.data.index).all():
        raise DatasetValidationError(
            "Split assignment does not match the bundled dataset."
        )
    if set(assignments.columns) != {"validation_group", "split"}:
        raise DatasetValidationError("Split assignment columns are invalid.")
    if assignments.split.value_counts().to_dict() != {
        "train": 287,
        "test": 133,
    }:
        raise DatasetValidationError("Split assignment row counts changed.")
    if not assignments.validation_group.equals(
        bundle.metadata.loc[assignments.index, "validation_group"]
    ):
        raise DatasetValidationError("Split identity groups do not match.")
    return assignments
