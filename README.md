# meditation-eeg-kit

A dataset-specific package scaffold for OpenNeuro ds001787. The current
implementation loads an existing prepared CSV bundle. Raw EEG preprocessing,
verified downloads and TNC computation have not yet been ported from the
research project. This scaffold does not claim to reproduce that pipeline.

## Installation

```sh
python -m pip install --pre meditation-eeg-kit
# For local development
python -m pip install -e .
```

## Load a prepared bundle

```python
from meditation_eeg_kit import load_dataset

dataset = load_dataset("../outputs/paper_aligned_v2")
X = dataset.data
y = dataset.target
metadata = dataset.metadata
```

The directory must contain `predictors.csv`, `labels.csv` and `metadata.csv`.
The loader validates identifiers and separates metadata from predictors.
Use `feature_set="alpha"` or `feature_set="anatomical_regions"` for subsets.
The default is the 128 electrode-band columns. Raw and prepared data are
not bundled with the distribution. A no-argument downloader is not yet
implemented.

## Target

Class 0 means meditation depth exceeds mind-wandering depth. Class 1 means
mind-wandering depth exceeds meditation depth. Tied and ambiguous answers
are excluded upstream. These are self-reported dominance labels.

## Evaluation

Rows from one identity are dependent. Participant-grouped splits and
chronological personal calibration answer different questions. Never use
random row splitting as evidence of unseen-person performance. The scaffold
loads saved fold metadata but does not yet implement split construction.
Current prepared tables use offline whole-recording ICA adaptation. ICA means
independent component analysis. They are not a prospective past-only pipeline.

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
