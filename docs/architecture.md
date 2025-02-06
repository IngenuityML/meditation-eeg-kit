# Architecture

The lightweight student installation loads numeric tables. An optional
preprocessing installation will rebuild them from this dataset's recordings.
The notebook must not be executed or imported by production package code.

Modules cover behavior logs, clock alignment, channels, artifact decisions,
window construction, features, quality, identity splits and provenance.
Their interfaces will be implemented while porting and verifying the existing
research code. Each stage must preserve an audit table and explicit units.

TNC means temporal neighborhood coding. Its optional representation bundles
must record encoder training identities and intervals. Fold-specific latent
coordinates must not be presented as one universal feature space.
