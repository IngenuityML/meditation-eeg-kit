# Personal-calibration benchmark

The package includes a fixed chronological assignment with 287 earlier
calibration probes and 133 later held-out probes across 13 identities. Each
identity has its own classifier. All 128 named channel-band features are used.
The split and this cohort have been examined repeatedly, so these are
exploratory reproduction results rather than independent confirmation.

| Model | Held-out F1 | Mean training F1 | Held-out balanced accuracy |
| --- | ---: | ---: | ---: |
| Logistic regression, alpha 10 | 0.707 | 0.986 | 0.712 |
| Logistic regression, alpha 1000 | 0.692 | 0.699 | 0.706 |
| Constrained random forest | 0.642 | 0.966 | 0.633 |
| Always predict mind-wandering | 0.702 | not fitted | 0.500 |

Target 1 is mind-wandering dominant. Its held-out prevalence is 72 of 133.
The alpha 10 model's F1 is 0.004 above the always-positive reference, and its
mean in-sample training F1 is 0.986. That combination does not establish that
the highest F1 will generalize. Alpha 1000 produces lower F1 with a much
smaller training-test gap and slightly lower ROC-AUC and average precision.
The forest also shows a large gap.

The split measures prediction of later intervals for identities with earlier
calibration data. It does not measure performance on new people or a future
independent session.
