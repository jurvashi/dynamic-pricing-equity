# Stage log: eda

- Run: 2026-12-10T12:06:17 (SAMPLE (demonstration only, not the study's findings))
- Produced by `notebooks/01_eda.ipynb` (self-contained); runtime 5 s
- Main sample: coverage >= 90%
- Figures: `eda_coverage.png`, `eda_event_calendar.png`, `eda_daily_use_distribution.png`, `eda_daily_load.png`, `eda_alignment_check.png`
- Tables: `eda_group_comparison.csv`, `eda_alignment_check.csv`

## Sample by coverage threshold

| tariff_group   |   households_with_2013_data |   kept_at_80% |   kept_at_90% |   kept_at_95% |   all_zero_households |   median_coverage |
|:---------------|----------------------------:|--------------:|--------------:|--------------:|----------------------:|------------------:|
| Std            |                          25 |            25 |            25 |            25 |                     0 |            0.9999 |
| ToU            |                          25 |            25 |            25 |            25 |                     0 |            0.9999 |

## Price events

| type   |   events |   median_hours |   min_hours |   max_hours |   weekend_or_holiday |   in_summer_time |   cross_midnight |   no_other_event_within_6h |
|:-------|---------:|---------------:|------------:|------------:|---------------------:|-----------------:|-----------------:|---------------------------:|
| High   |       69 |              6 |           3 |          24 |                   24 |               32 |                9 |                         43 |
| Low    |       92 |              6 |           2 |          30 |                   28 |               38 |               37 |                         45 |
- Back-to-back event pairs (no Normal half-hour between): 51

## Group comparison (household metrics, by group)

| tariff_group   | metric             |   households |      mean |     p10 |   median |       p90 |
|:---------------|:-------------------|-------------:|----------:|--------:|---------:|----------:|
| Std            | kwh_per_day        |           25 | 10.55     | 6.3     |   9.186  | 18.74     |
| Std            | evening_peak_share |           25 |  0.236    | 0.1874  |   0.2348 |  0.2714   |
| Std            | night_share        |           25 |  0.1432   | 0.08159 |   0.1487 |  0.1978   |
| Std            | zero_share         |           25 |  0.007701 | 0       |   0      |  0.003082 |
| Std            | coverage           |           25 |  0.9998   | 0.9997  |   0.9999 |  1        |
| ToU            | kwh_per_day        |           25 |  8.725    | 2.56    |   8.095  | 17.46     |
| ToU            | evening_peak_share |           25 |  0.2265   | 0.1777  |   0.2184 |  0.2967   |
| ToU            | night_share        |           25 |  0.1375   | 0.08071 |   0.1373 |  0.1945   |
| ToU            | zero_share         |           25 |  0.0193   | 0       |   0      |  0.001644 |
| ToU            | coverage           |           25 |  0.9998   | 0.9997  |   0.9999 |  1        |

## Daily peak (time of highest mean kW)

| tariff_group   | season   | day_type   | peak_local_time   |   mean_kw |
|:---------------|:---------|:-----------|:------------------|----------:|
| Std            | BST      | weekday    | 19:00             |    0.5595 |
| Std            | BST      | weekend    | 20:00             |    0.552  |
| Std            | GMT      | weekday    | 18:30             |    0.8658 |
| Std            | GMT      | weekend    | 18:00             |    0.8599 |
| ToU            | BST      | weekday    | 20:00             |    0.5623 |
| ToU            | BST      | weekend    | 20:00             |    0.5358 |
| ToU            | GMT      | weekday    | 19:30             |    0.7648 |
| ToU            | GMT      | weekend    | 18:00             |    0.7404 |

## Alignment check: step location, D13 control-adjusted vs first version

| type   | season   | edge   |   step_at_offset_adjusted | pass_adjusted   |   step_at_offset_first_version | pass_first_version   |
|:-------|:---------|:-------|--------------------------:|:----------------|-------------------------------:|:---------------------|
| High   | BST      | end    |                         2 | False           |                              2 | False                |
| High   | BST      | start  |                         0 | True            |                             -1 | False                |
| High   | GMT      | end    |                         0 | True            |                              0 | True                 |
| High   | GMT      | start  |                         0 | True            |                              1 | False                |
| Low    | BST      | end    |                         0 | True            |                              0 | True                 |
| Low    | BST      | start  |                         0 | True            |                              0 | True                 |
| Low    | GMT      | end    |                        -2 | False           |                             -1 | False                |
| Low    | GMT      | start  |                         0 | True            |                              0 | True                 |
- **Alignment verdict (D13, control-adjusted, direction-aware): FAIL**
- First-version check (raw ratio, largest jump either direction): FAIL
