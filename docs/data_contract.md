# Prepared data contract

Three UTF-8 CSV files share a unique nonmissing `probe_id` column:

- `predictors.csv` contains EEG measurements and no target or identifiers
  other than the join key.
- `labels.csv` contains `probe_id` and binary `target`.
- `metadata.csv` contains `probe_id` and audit/splitting information.

The package includes these tables from the corrected 748-row project export.
It also accepts an external directory with the same contract. All three files
must contain identical probe sets. The loader aligns labels and metadata to
predictor order. EEG means electroencephalography. Fz and
FCz are frontal-midline electrode names. Theta is 4-7 Hz and alpha is 9-11
Hz in the current extraction. A channel is one sensor signal. A probe is
one questionnaire sequence. A recording is one acquisition session.

Electrode columns are exposed as names such as `fz_theta_log_power`.
Values are log10 averaged Morlet wavelet power in microvolt-squared units.
These are measurements, not causal effects or guarantees of predictiveness.
The prepared data manifest records the wavelet settings, filter and source
checksums. The processing implementation itself is not included in this
package. Source column names are retained in the feature dictionary.

`load_personal_calibration_split` returns the fixed 287/133 chronological
assignment for the project's historical benchmark. The same 13 identities
appear in calibration and test rows. It evaluates later intervals for known
people and must not be interpreted as a new-identity evaluation.
