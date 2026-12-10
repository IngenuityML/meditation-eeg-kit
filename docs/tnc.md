# Temporal neighborhood coding placeholders

TNC means temporal neighborhood coding. It is a proposed way to learn EEG
representations from temporal relationships without using state labels.

Version 0.1.0 exposes dummy configuration and encoder interfaces. It does
not train, load checkpoints, compute embeddings or provide a validated TNC
model. Calling fit or transform raises TNCNotImplementedError. It never
returns zeros, random embeddings or a false success status.

```python
from meditation_eeg_kit.tnc import TNC_IMPLEMENTED, TNCConfig, TNCEncoder

assert not TNC_IMPLEMENTED
encoder = TNCEncoder(TNCConfig(embedding_dimension=16))
planned_columns = encoder.get_feature_names_out()
```

The proposed schema contains temporal means and standard deviations of
latent coordinates. These are schema names, not computed EEG measurements.
No PyTorch installation, GPU or model download is required for these stubs.

Before implementation, training must be isolated from test identities for
unseen-person evaluation. Chronological evaluation must exclude later test
intervals. Whole-recording adaptation and fold-specific coordinate systems
must be documented. TNC must not silently change the validated table loader.

The stable 0.1.0 release covers the prepared-table loader and these explicit
placeholder interfaces. Raw EEG preprocessing remains a scaffold. A stable
version number does not imply completion of every planned component.
