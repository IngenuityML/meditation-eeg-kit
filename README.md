# meditation-eeg-kit

A dataset-specific package for named, prepared features from OpenNeuro
ds001787. It includes the cleaned project table and the project's fixed
personal-calibration benchmark. Raw EEG preprocessing and TNC computation
have not been ported into the package.

## Installation

```sh
python -m pip install 'meditation-eeg-kit[analysis]'
# For local development
python -m pip install -e .
```

## Load a prepared bundle

```python
from meditation_eeg_kit import load_dataset

dataset = load_dataset()
X = dataset.data
y = dataset.target
metadata = dataset.metadata
```

The default loads the included 748-row table. Alternatively, pass a directory
containing `predictors.csv`, `labels.csv` and `metadata.csv`. The loader
validates identifiers and separates metadata from predictors. Use
`feature_set="alpha"` or `feature_set="anatomical_regions"` for subsets.
The default is the 128 electrode-band columns.

## Target

Class 0 means meditation depth exceeds mind-wandering depth. Class 1 means
mind-wandering depth exceeds meditation depth. Tied and ambiguous answers
are excluded upstream. These are self-reported dominance labels.

## Evaluation

Rows from one identity are dependent. The package provides a fixed 287/133
chronological personal-calibration assignment through
`load_personal_calibration_split`. It exists to reproduce this project's
benchmark. It is not a prospective unseen-person split. The prepared features
were derived after offline whole-recording artifact adaptation using ICA,
independent component analysis. The package does not process raw EEG, and the
prepared pipeline is not a past-only evaluation.

See [`docs/benchmark.md`](docs/benchmark.md) for model results and their
limitations.

## Development

```sh
python -m pip install -e ".[dev,preprocessing]"
python -m pytest
ruff check .
python -m build
python -m twine check dist/*
```

See `docs/architecture.md`, `docs/data_contract.md` and
`docs/implementation_status.md`. Automated development releases are published after successful main pushes.
See `docs/publishing.md`.

## TNC interfaces

Version 0.1.0 includes explicit TNC placeholders. Training and inference
raise `TNCNotImplementedError`. No embeddings or model are included.
See `docs/tnc.md`. The prepared-table loader remains functional.
