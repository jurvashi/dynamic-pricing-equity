# Stage log: eda

- Run: 2026-12-10T10:41:44 (full data)
- Produced by `notebooks/01_eda.ipynb` (self-contained); runtime 17 s
- Main sample: coverage >= 90%
- Figures: `eda_coverage.png`, `eda_event_calendar.png`, `eda_daily_use_distribution.png`, `eda_daily_load.png`, `eda_alignment_check.png`
- Tables: `eda_group_comparison.csv`, `eda_alignment_check.csv`

## Sample by coverage threshold

| tariff_group   |   households_with_2013_data |   kept_at_80% |   kept_at_90% |   kept_at_95% |   all_zero_households |   median_coverage |
|:---------------|----------------------------:|--------------:|--------------:|--------------:|----------------------:|------------------:|
| Std            |                        4411 |          4138 |          4071 |          4034 |                     2 |            0.9999 |
| ToU            |                        1117 |          1046 |          1038 |          1032 |                     0 |            0.9999 |

## Price events

| type   |   events |   median_hours |   min_hours |   max_hours |   weekend_or_holiday |   in_summer_time |   cross_midnight |   no_other_event_within_6h |
|:-------|---------:|---------------:|------------:|------------:|---------------------:|-----------------:|-----------------:|---------------------------:|
| High   |       69 |              6 |           3 |          24 |                   24 |               32 |                9 |                         43 |
| Low    |       92 |              6 |           2 |          30 |                   28 |               38 |               37 |                         45 |
- Back-to-back event pairs (no Normal half-hour between): 51

## Group comparison (household metrics, by group)

| tariff_group   | metric             |   households |     mean |     p10 |   median |       p90 |
|:---------------|:-------------------|-------------:|---------:|--------:|---------:|----------:|
| Std            | kwh_per_day        |         4071 | 10.26    | 3.574   |   8.443  | 18.34     |
| Std            | evening_peak_share |         4069 |  0.2295  | 0.1754  |   0.226  |  0.2876   |
| Std            | night_share        |         4069 |  0.1499  | 0.08534 |   0.1395 |  0.2148   |
| Std            | zero_share         |         4071 |  0.01187 | 0       |   0      |  0.003767 |
| Std            | coverage           |         4071 |  0.9986  | 0.9991  |   0.9999 |  1        |
| ToU            | kwh_per_day        |         1038 |  9.432   | 3.467   |   7.919  | 16.89     |
| ToU            | evening_peak_share |         1038 |  0.233   | 0.1819  |   0.2305 |  0.2862   |
| ToU            | night_share        |         1038 |  0.1418  | 0.08677 |   0.1366 |  0.1995   |
| ToU            | zero_share         |         1038 |  0.01052 | 0       |   0      |  0.002301 |
| ToU            | coverage           |         1038 |  0.9991  | 0.9993  |   0.9999 |  1        |

## Daily peak (time of highest mean kW)

| tariff_group   | season   | day_type   | peak_local_time   |   mean_kw |
|:---------------|:---------|:-----------|:------------------|----------:|
| Std            | BST      | weekday    | 20:30             |    0.5428 |
| Std            | BST      | weekend    | 20:00             |    0.5308 |
| Std            | GMT      | weekday    | 18:30             |    0.7902 |
| Std            | GMT      | weekend    | 18:30             |    0.7945 |
| ToU            | BST      | weekday    | 19:00             |    0.4963 |
| ToU            | BST      | weekend    | 20:00             |    0.491  |
| ToU            | GMT      | weekday    | 18:30             |    0.7528 |
| ToU            | GMT      | weekend    | 18:30             |    0.741  |

## Alignment check: step location, D13 control-adjusted vs first version

| type   | season   | edge   |   step_at_offset_adjusted | pass_adjusted   |   step_at_offset_first_version | pass_first_version   |
|:-------|:---------|:-------|--------------------------:|:----------------|-------------------------------:|:---------------------|
| High   | BST      | end    |                         0 | True            |                              3 | False                |
| High   | BST      | start  |                         0 | True            |                              0 | True                 |
| High   | GMT      | end    |                         0 | True            |                              0 | True                 |
| High   | GMT      | start  |                         0 | True            |                              0 | True                 |
| Low    | BST      | end    |                         0 | True            |                              0 | True                 |
| Low    | BST      | start  |                         0 | True            |                              0 | True                 |
| Low    | GMT      | end    |                         0 | True            |                              0 | True                 |
| Low    | GMT      | start  |                         0 | True            |                              0 | True                 |
- **Alignment verdict (D13, control-adjusted, direction-aware): PASS**
- First-version check (raw ratio, largest jump either direction): FAIL
