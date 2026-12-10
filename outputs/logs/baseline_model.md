# Stage log: baseline_model

- Run: 2026-12-10T08:22:04 (full data)
- Produced by `report.ipynb` §6.3 A (formerly `notebooks/04_baseline_model.ipynb`); runtime 775 s; peak memory of the report kernel so far 11.1 GB
- Households: 5,109 (1,038 ToU, 4,071 Std), coverage >= 90%
- Model: per-household ridge, 116 inputs (half-hour x day type, month, Std mean, Std mean x 3-h block), alpha = 0.01 by 5-fold whole-week CV; model used: ridge
- Training rows: Normal half-hours outside all event windows. Predicted: 25,708,628 event-window half-hours (260,835 negative predictions, kept)
- Output: data/processed/usual_2013.parquet

## Penalty choice (5-fold whole-week CV; mean over households of held-out MSE, kWh²)

|   alpha |   mean_household_mse | chosen   |
|--------:|---------------------:|:---------|
|    0.01 |             0.03933  | True     |
|    0.1  |             0.039528 | False    |
|    1    |             0.040118 | False    |
|   10    |             0.040899 | False    |
|  100    |             0.043318 | False    |

## Ridge vs LightGBM on 200 households (held-out weeks)

| model              |   held_out_half_hours |   MAE_kwh |    bias_kwh |
|:-------------------|----------------------:|----------:|------------:|
| ridge (alpha=0.01) |               2493776 |  0.10232  | -1.4419e-05 |
| LightGBM           |               2493776 |  0.098891 | -0.00018158 |
- LightGBM MAE gain over ridge: +3.4%; rule (>= 5% AND |bias| no larger) -> **ridge**

## Held-out-week accuracy, ridge alpha=0.01 (kWh per half-hour; bias = predicted - actual)

| group   | segment         |   held_out_half_hours |   mean_actual_kwh |    bias_kwh |   MAE_kwh |   RMSE_kwh |   bias_pct_of_actual |
|:--------|:----------------|----------------------:|------------------:|------------:|----------:|-----------:|---------------------:|
| ToU     | all held-out    |              12943297 |           0.19503 | -4.8125e-05 |  0.09542  |    0.18392 |           -0.024675  |
| ToU     | evening 16-20 h |               2231738 |           0.26923 | -4.0068e-05 |  0.13409  |    0.23201 |           -0.014883  |
| ToU     | night 0-6 h     |               3132520 |           0.11066 | -6.7829e-05 |  0.045687 |    0.09793 |           -0.061295  |
| Std     | all held-out    |              50743781 |           0.21248 | -1.0174e-05 |  0.10449  |    0.20183 |           -0.0047883 |
| Std     | evening 16-20 h |               8749543 |           0.28629 | -6.6968e-06 |  0.14148  |    0.24616 |           -0.0023391 |
| Std     | night 0-6 h     |              12281198 |           0.13189 | -8.5213e-06 |  0.055851 |    0.12903 |           -0.0064611 |

## Per-household held-out bias (kWh per half-hour)

| grp   |   count |        mean |        std |        min |         5% |         50% |        95% |       max |
|:------|--------:|------------:|-----------:|-----------:|-----------:|------------:|-----------:|----------:|
| Std   |   4,071 | -1.017e-05  | 0.00075726 | -0.0090026 | -0.0011255 |  1.5044e-05 | 0.00094876 | 0.0064978 |
| ToU   |   1,038 | -4.8152e-05 | 0.00068092 | -0.0064101 | -0.0010548 | -3.2089e-06 | 0.00078714 | 0.0044956 |
