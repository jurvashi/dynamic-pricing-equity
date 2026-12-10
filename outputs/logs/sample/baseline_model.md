# Stage log: baseline_model

- Run: 2026-12-09T22:25:24 (SAMPLE (demonstration only, not the study's findings))
- Produced by `report.ipynb` §6.3 A (formerly `notebooks/04_baseline_model.ipynb`); runtime 58 s; peak memory of the report kernel so far 0.9 GB
- Households: 50 (25 ToU, 25 Std), coverage >= 90%
- Model: per-household ridge, 116 inputs (half-hour x day type, month, Std mean, Std mean x 3-h block), alpha = 0.01 by 5-fold whole-week CV; model used: ridge
- Training rows: Normal half-hours outside all event windows. Predicted: 251,967 event-window half-hours (2,691 negative predictions, kept)
- Output: data/processed/usual_2013.parquet

## Penalty choice (5-fold whole-week CV; mean over households of held-out MSE, kWh²)

|   alpha |   mean_household_mse | chosen   |
|--------:|---------------------:|:---------|
|    0.01 |             0.031516 | True     |
|    0.1  |             0.031521 | False    |
|    1    |             0.031564 | False    |
|   10    |             0.031731 | False    |
|  100    |             0.033158 | False    |

## Ridge vs LightGBM on 50 households (held-out weeks)

| model              |   held_out_half_hours |   MAE_kwh |    bias_kwh |
|:-------------------|----------------------:|----------:|------------:|
| ridge (alpha=0.01) |                623850 |  0.097982 | -0.00016645 |
| LightGBM           |                623850 |  0.094813 | -0.00013854 |
- LightGBM MAE gain over ridge: +3.2%; rule (>= 5% AND |bias| no larger) -> **ridge**

## Held-out-week accuracy, ridge alpha=0.01 (kWh per half-hour; bias = predicted - actual)

| group   | segment         |   held_out_half_hours |   mean_actual_kwh |    bias_kwh |   MAE_kwh |   RMSE_kwh |   bias_pct_of_actual |
|:--------|:----------------|----------------------:|------------------:|------------:|----------:|-----------:|---------------------:|
| ToU     | all held-out    |                311932 |          0.1799   | -0.00017917 |  0.09167  |   0.17369  |            -0.09959  |
| ToU     | evening 16-20 h |                 53791 |          0.24681  | -8.7723e-05 |  0.13235  |   0.22829  |            -0.035543 |
| ToU     | night 0-6 h     |                 75484 |          0.098306 | -0.00021689 |  0.042129 |   0.083605 |            -0.22063  |
| Std     | all held-out    |                311918 |          0.21896  | -0.00015373 |  0.10429  |   0.18128  |            -0.070209 |
| Std     | evening 16-20 h |                 53784 |          0.31325  | -0.00015815 |  0.15132  |   0.23875  |            -0.050489 |
| Std     | night 0-6 h     |                 75482 |          0.11973  |  3.0633e-05 |  0.050911 |   0.093951 |             0.025584 |

## Per-household held-out bias (kWh per half-hour)

| grp   |   count |        mean |        std |        min |         5% |         50% |        95% |        max |
|:------|--------:|------------:|-----------:|-----------:|-----------:|------------:|-----------:|-----------:|
| Std   |      25 | -0.00015365 | 0.00045466 | -0.0012511 | -0.0010696 | -8.0587e-05 | 0.00028195 | 0.00072662 |
| ToU   |      25 | -0.00017915 | 0.00050824 | -0.0021674 | -0.0008881 | -7.9888e-05 | 0.00033966 | 0.00040961 |
