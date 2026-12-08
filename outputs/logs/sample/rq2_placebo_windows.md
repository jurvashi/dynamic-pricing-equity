# Stage log: rq2_placebo_windows (D29, ADDED AFTER RESULTS)

- Run: 2026-12-07T21:58:41 (SAMPLE (demonstration only, not the study's findings))
- Produced by `report.ipynb` §6.4 (formerly `notebooks/05b_rq2_placebo_windows.ipynb`); runtime 19 s; peak memory of the report kernel so far 0.9 GB
- Households: 25 ToU (rule), 25 Std (descriptive), coverage >= 90%
- Fake-window half-hours: 5,748 (High 704, Low 1,492, Normal 3,552); real-window half-hours: 5,040
- Ridge refit with alpha = 0.01 (notebook 04), trained on Normal half-hours outside real AND fake windows; 287,347 fake-window predictions
- Real mean C - B = £-9.3355; rule (b) threshold = £2.3339
- **Verdict: FAIL** (mean R_fake £+3.1896, 95% CI -1.6642 to +8.6685)

## Mean training half-hours per ToU household by month: refit vs notebook 04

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

## Descriptive breakdown (not part of the rule)

| group     | quantity                                                           |   estimate |      ci_low |    ci_high | unit   |
|:----------|:-------------------------------------------------------------------|-----------:|------------:|-----------:|:-------|
| ToU       | mean R_fake (all fake-window half-hours)                           |  3.1896    |  -1.6642    |  8.6685    | £/yr   |
| ToU       | mean R_fake from fake High half-hours                              |  2.3968    |  -1.4224    |  6.7532    | £/yr   |
| ToU       | mean R_fake from fake Low half-hours                               |  0.19794   |  -0.077441  |  0.47951   | £/yr   |
| ToU       | mean R_fake from fake Normal half-hours                            |  0.59485   |  -0.70014   |  1.8729    | £/yr   |
| ToU       | implied % change in fake High half-hours                           |  2.3997    |  -1.6401    |  6.2326    | %      |
| ToU       | mean (actual - usual) per half-hour, fake High                     |  0.0050664 |  -0.0030065 |  0.014276  | kWh    |
| ToU       | implied % change in fake Low half-hours                            |  1.8874    |  -0.82234   |  4.2557    | %      |
| ToU       | mean (actual - usual) per half-hour, fake Low                      |  0.0033236 |  -0.0013022 |  0.0080513 | kWh    |
| ToU       | share of households with R_fake < 0                                |  0.4       |   0.24      |  0.6       | share  |
| Std       | mean R_fake (all fake-window half-hours)                           |  1.5823    |  -2.1636    |  5.3862    | £/yr   |
| Std       | mean R_fake from fake High half-hours                              |  1.4428    |  -1.189     |  4.2744    | £/yr   |
| Std       | mean R_fake from fake Low half-hours                               | -0.071044  |  -0.39283   |  0.25874   | £/yr   |
| Std       | mean R_fake from fake Normal half-hours                            |  0.21055   |  -1.1064    |  1.3955    | £/yr   |
| Std       | implied % change in fake High half-hours                           |  1.2033    |  -0.96077   |  3.8108    | %      |
| Std       | mean (actual - usual) per half-hour, fake High                     |  0.0030506 |  -0.0025126 |  0.0090444 | kWh    |
| Std       | implied % change in fake Low half-hours                            | -0.54675   |  -3.0665    |  1.8932    | %      |
| Std       | mean (actual - usual) per half-hour, fake Low                      | -0.0011931 |  -0.0065978 |  0.0043466 | kWh    |
| Std       | share of households with R_fake < 0                                |  0.48      |   0.28      |  0.68      | share  |
| ToU - Std | gap in mean (actual - usual) per half-hour, fake High              |  0.0020158 |  -0.008151  |  0.01266   | kWh    |
| ToU - Std | gap in mean (actual - usual) per half-hour, fake Low               |  0.0045166 |  -0.0028033 |  0.011763  | kWh    |
| ToU - Std | gap in mean R_fake                                                 |  1.6073    |  -4.8711    |  8.1541    | £/yr   |
| ToU       | mean C - B on REAL windows, refitted models (without fake windows) | -7.4651    | -14.108     | -1.3823    | £/yr   |
| ToU       | mean C - B on REAL windows, notebook 05                            | -9.3355    | -15.458     | -3.88      | £/yr   |
