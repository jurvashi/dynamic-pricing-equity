# Stage log: eda

- Run: 2026-12-02T19:28:35 (full data)
- Runtime: 7 s

## Analysis sample (coverage ≥ 0.9)


| tariff_group | households | readings |
|---|---|---|
| Std | 4,071 | 71,227,166 |
| ToU | 1,038 | 18,168,540 |


## Group comparison (household-level metrics summarised by group)


| tariff_group | metric | households | mean | p10 | median | p90 |
|---|---|---|---|---|---|---|
| Std | kwh_per_day | 4,071 | 10.2609 | 3.5738 | 8.4426 | 18.3357 |
| Std | evening_peak_share | 4,069 | 0.2295 | 0.1754 | 0.226 | 0.2876 |
| Std | night_share | 4,069 | 0.1499 | 0.0853 | 0.1395 | 0.2148 |
| Std | zero_share | 4,071 | 0.0119 | 0 | 0 | 0.0038 |
| Std | coverage | 4,071 | 0.9986 | 0.9991 | 0.9999 | 1 |
| ToU | kwh_per_day | 1,038 | 9.4318 | 3.4673 | 7.9187 | 16.8869 |
| ToU | evening_peak_share | 1,038 | 0.233 | 0.1819 | 0.2305 | 0.2862 |
| ToU | night_share | 1,038 | 0.1418 | 0.0868 | 0.1366 | 0.1995 |
| ToU | zero_share | 1,038 | 0.0105 | 0 | 0 | 0.0023 |
| ToU | coverage | 1,038 | 0.9991 | 0.9993 | 0.9999 | 1 |

- Descriptive only. Groups self-selected into the tariff; differences are not effects of the tariff.

## Daily load profile


| tariff_group | season | day_type | peak_local_time | mean_kw |
|---|---|---|---|---|
| Std | BST | weekday | 20:30 | 0.543 |
| Std | BST | weekend | 20:00 | 0.531 |
| Std | GMT | weekday | 18:30 | 0.79 |
| Std | GMT | weekend | 18:30 | 0.795 |
| ToU | BST | weekday | 19:00 | 0.496 |
| ToU | BST | weekend | 20:00 | 0.491 |
| ToU | GMT | weekday | 18:30 | 0.753 |
| ToU | GMT | weekend | 18:30 | 0.741 |


## Alignment check (D1)


| type | season | edge | step_at_offset | pass |
|---|---|---|---|---|
| High | BST | end | 3 | False |
| High | BST | start | 0 | True |
| High | GMT | end | 0 | True |
| High | GMT | start | 0 | True |
| Low | BST | end | 0 | True |
| Low | BST | start | 0 | True |
| Low | GMT | end | 0 | True |
| Low | GMT | start | 0 | True |

- **alignment verdict**: FAIL
- **The aligned ToU response does not switch at offset 0 for every type/season/edge. Reported as is; nothing was tuned.**
- Figures: `eda_daily_load.png`, `eda_event_calendar.png`, `eda_coverage.png`, `eda_alignment_check.png`.
