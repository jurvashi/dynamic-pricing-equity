# Stage log: rq2_placebo_windows (D29, ADDED AFTER RESULTS)

- Run: 2026-12-10T07:46:41 (SAMPLE (demonstration only, not the study's findings))
- Produced by `report.ipynb` §6.3 C (formerly `notebooks/05b_rq2_placebo_windows.ipynb`); runtime 8 s; peak memory of the report kernel so far 0.9 GB
- Households: 25 ToU (rule), 25 Std (descriptive), coverage >= 90%
- Fake-window half-hours: 5,748 (High 704, Low 1,492, Normal 3,552); real-window half-hours: 5,040
- Ridge refit with alpha = 0.01 (part A), trained on Normal half-hours outside real AND fake windows; 287,347 fake-window predictions
- Real mean C - B = £-9.3355; rule (b) threshold = £2.3339
- **Verdict: FAIL** (mean R_fake £+3.1896, 95% CI -1.6642 to +8.6685)

## Mean training half-hours per ToU household by month: refit vs part A

|   month |   train_refit |   train_nb04 |   share_kept |
|--------:|--------------:|-------------:|-------------:|
|       1 |        284    |     1,037.9  |      0.27363 |
|       2 |        355.12 |       809.04 |      0.43894 |
|       3 |        309.96 |       975.88 |      0.31762 |
|       4 |        711.92 |     1,113.8  |      0.63918 |
|       5 |        749.84 |     1,129.8  |      0.66367 |
|       6 |        637.96 |       953.92 |      0.66878 |
|       7 |        879.8  |     1,125.7  |      0.78157 |
|       8 |        613.88 |     1,255.9  |      0.4888  |
|       9 |        683.96 |     1,164    |      0.58761 |
|      10 |        785.68 |     1,093.7  |      0.71838 |
|      11 |        350    |     1,049.9  |      0.33336 |
|      12 |        367.88 |       767.8  |      0.47914 |

## D29 verdict (ToU households; added after results)

| check                                                               |   mean_R_fake_gbp_per_year |   ci_low |   ci_high | a_ci_includes_0   |   abs_mean |   real_mean_C_minus_B |   threshold_25pct | b_below_threshold   |   share_of_real | verdict   |
|:--------------------------------------------------------------------|---------------------------:|---------:|----------:|:------------------|-----------:|----------------------:|------------------:|:--------------------|----------------:|:----------|
| D29 placebo-window behavioural component, ToU (added after results) |                     3.1896 |  -1.6642 |    8.6685 | True              |     3.1896 |               -9.3355 |            2.3339 | False               |         0.34166 | FAIL      |
