# Implementation status

Implemented: build metadata, import package, command-line version reporting,
typed bundle, strict prepared-table loading, feature naming and dictionaries.
Explicit TNC configuration, schema and encoder placeholders are available.
Training and inference deliberately raise an unimplemented exception.

Scaffold only: raw downloads, behavioral parsing, alignment, channel handling,
artifact reconstruction, signal windows, feature extraction, quality audits,
split construction, source checksums and raw-pipeline orchestration.

Before release: migrate and test the corrected parser and all scientific
stages, replace implicit research paths with explicit configuration, freeze
the feature contract, validate wheel installation,
and verify dataset attribution. No TNC encoder or data is included.
