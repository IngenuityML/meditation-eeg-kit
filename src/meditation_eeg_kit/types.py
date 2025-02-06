"""We define the student-facing dataset container."""

from dataclasses import dataclass

import pandas as pd


@dataclass(frozen=True)
class DatasetBundle:
    """We separate predictors, outcomes, metadata and measurement definitions.

    Attributes:
        data: Numeric EEG predictors with probe IDs as their index.
        target: Aligned binary self-report dominance labels.
        metadata: Aligned identity, recording and timing fields.
        feature_dictionary: Source names, descriptions and units.
        description: Dataset and target scope.
    """

    data: pd.DataFrame
    target: pd.Series
    metadata: pd.DataFrame
    feature_dictionary: pd.DataFrame
    description: str

    @property
    def feature_names(self) -> list[str]:
        """We return the ordered predictor names.

        Returns:
            Names matching the columns of data.
        """
        return self.data.columns.tolist()

    @property
    def target_names(self) -> list[str]:
        """We return class meanings in numeric order.

        Returns:
            Names for targets zero and one.
        """
        return ["meditation_dominant", "mind_wandering_dominant"]
