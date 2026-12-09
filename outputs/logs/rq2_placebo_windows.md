# Stage log: rq2_placebo_windows (D29, ADDED AFTER RESULTS)

- Run: 2026-12-09T15:10:53 (full data)
- Produced by `report.ipynb` §6.4 (formerly `notebooks/05b_rq2_placebo_windows.ipynb`); runtime 239 s; peak memory of the report kernel so far 10.4 GB
- Households: 1,038 ToU (rule), 4,071 Std (descriptive), coverage >= 90%
- Fake-window half-hours: 5,814 (High 740, Low 1,474, Normal 3,600); real-window half-hours: 5,040
- Ridge refit with alpha = 0.01 (notebook 04), trained on Normal half-hours outside real AND fake windows; 29,667,585 fake-window predictions
- Real mean C - B = £-7.0335; rule (b) threshold = £1.7584
- **Verdict: PASS** (mean R_fake £+0.1315, 95% CI -0.5936 to +0.8186)

## Mean training half-hours per ToU household by month: refit vs notebook 04

|   month |   train_refit |   train_nb04 |   share_kept |
|--------:|--------------:|-------------:|-------------:|
|       1 |        269.92 |     1,037.6  |      0.26014 |
|       2 |        203.7  |       808.95 |      0.2518  |
|       3 |        373.86 |       975.6  |      0.38321 |
|       4 |        705.65 |     1,113.5  |      0.63373 |
|       5 |        635.74 |     1,129.5  |      0.56285 |
|       6 |        511.82 |       953.7  |      0.53666 |
|       7 |        807.34 |     1,125    |      0.71764 |
|       8 |        931.54 |     1,255.4  |      0.742   |
|       9 |        623.46 |     1,163.2  |      0.53599 |
|      10 |        887.15 |     1,093    |      0.81166 |
|      11 |        387.64 |     1,048.9  |      0.36957 |
|      12 |        322.89 |       765.09 |      0.42203 |

## D29 verdict (ToU households; added after results)

| check                                                               |   mean_R_fake_gbp_per_year |   ci_low |   ci_high | a_ci_includes_0   |   abs_mean |   real_mean_C_minus_B |   threshold_25pct | b_below_threshold   |   share_of_real | verdict   |
|:--------------------------------------------------------------------|---------------------------:|---------:|----------:|:------------------|-----------:|----------------------:|------------------:|:--------------------|----------------:|:----------|
| D29 placebo-window behavioural component, ToU (added after results) |                    0.13153 | -0.59356 |    0.8186 | True              |    0.13153 |               -7.0335 |            1.7584 | True                |          0.0187 | PASS      |

## Descriptive breakdown (not part of the rule)

| group     | quantity                                                           |    estimate |      ci_low |     ci_high | unit   |
|:----------|:-------------------------------------------------------------------|------------:|------------:|------------:|:-------|
| ToU       | mean R_fake (all fake-window half-hours)                           |  0.13153    | -0.59356    |  0.8186     | £/yr   |
| ToU       | mean R_fake from fake High half-hours                              |  0.22135    | -0.31355    |  0.72999    | £/yr   |
| ToU       | mean R_fake from fake Low half-hours                               | -0.015009   | -0.063382   |  0.03395    | £/yr   |
| ToU       | mean R_fake from fake Normal half-hours                            | -0.074811   | -0.32128    |  0.17451    | £/yr   |
| ToU       | implied % change in fake High half-hours                           |  0.18851    | -0.26545    |  0.62572    | %      |
| ToU       | mean (actual - usual) per half-hour, fake High                     |  0.00044462 | -0.00062814 |  0.0014658  | kWh    |
| ToU       | implied % change in fake Low half-hours                            | -0.13291    | -0.56068    |  0.3097     | %      |
| ToU       | mean (actual - usual) per half-hour, fake Low                      | -0.00025432 | -0.0010762  |  0.00057711 | kWh    |
| ToU       | share of households with R_fake < 0                                |  0.47013    |  0.44025    |  0.50096    | share  |
| Std       | mean R_fake (all fake-window half-hours)                           |  0.071387   | -0.28917    |  0.45413    | £/yr   |
| Std       | mean R_fake from fake High half-hours                              |  0.032686   | -0.25362    |  0.32628    | £/yr   |
| Std       | mean R_fake from fake Low half-hours                               |  0.0028526  | -0.024319   |  0.029709   | £/yr   |
| Std       | mean R_fake from fake Normal half-hours                            |  0.035849   | -0.10844    |  0.18563    | £/yr   |
| Std       | implied % change in fake High half-hours                           |  0.025129   | -0.19966    |  0.25656    | %      |
| Std       | mean (actual - usual) per half-hour, fake High                     |  6.3861e-05 | -0.00051106 |  0.00065202 | kWh    |
| Std       | implied % change in fake Low half-hours                            |  0.022736   | -0.19659    |  0.23926    | %      |
| Std       | mean (actual - usual) per half-hour, fake Low                      |  4.7741e-05 | -0.00041435 |  0.00050282 | kWh    |
| Std       | share of households with R_fake < 0                                |  0.49963    |  0.48416    |  0.51437    | share  |
| ToU - Std | gap in mean (actual - usual) per half-hour, fake High              |  0.00038076 | -0.00081128 |  0.0015558  | kWh    |
| ToU - Std | gap in mean (actual - usual) per half-hour, fake Low               | -0.00030206 | -0.0012311  |  0.00063461 | kWh    |
| ToU - Std | gap in mean R_fake                                                 |  0.06014    | -0.75353    |  0.85845    | £/yr   |
| ToU       | mean C - B on REAL windows, refitted models (without fake windows) | -7.0511     | -8.0027     | -6.0551     | £/yr   |
| ToU       | mean C - B on REAL windows, notebook 05                            | -7.0335     | -7.9546     | -6.1266     | £/yr   |
