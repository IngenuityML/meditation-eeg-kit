# Implementation status

Implemented: build metadata, import package, command-line version reporting,
typed bundle, strict prepared-table loading, feature naming and dictionaries.
The corrected 748-row prepared table is bundled. No-argument loading exposes
the 128 named electrode-band features, binary self-report target and metadata.
The 287/133 chronological personal-calibration assignment is versioned in the
package and validated against probe IDs and identity groups. Explicit TNC
configuration, schema and encoder placeholders are available. TNC training
and inference deliberately raise an unimplemented exception.

Not included in the package: raw downloads, behavioral parsing, alignment,
channel handling, artifact reconstruction, signal windows, feature extraction,
quality audits and raw-pipeline orchestration. The bundled features were
prepared by the research project using offline whole-recording artifact
adaptation. The package does not reproduce those raw-signal steps. No TNC
encoder or raw EEG files are included.
