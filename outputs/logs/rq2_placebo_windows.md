# Stage log: rq2_placebo_windows (D29, ADDED AFTER RESULTS)

- Run: 2026-12-10T09:32:23 (full data)
- Produced by `report.ipynb` §6.3 C (formerly `notebooks/05b_rq2_placebo_windows.ipynb`); runtime 291 s; peak memory of the report kernel so far 11.1 GB
- Households: 1,038 ToU (rule), 4,071 Std (descriptive), coverage >= 90%
- Fake-window half-hours: 5,814 (High 740, Low 1,474, Normal 3,600); real-window half-hours: 5,040
- Ridge refit with alpha = 0.01 (part A), trained on Normal half-hours outside real AND fake windows; 29,667,585 fake-window predictions
- Real mean C - B = £-7.0335; rule (b) threshold = £1.7584
- **Verdict: PASS** (mean R_fake £+0.1315, 95% CI -0.5936 to +0.8186)

## Mean training half-hours per ToU household by month: refit vs part A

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
