# Stage log: clean

- Run: 2026-12-10T10:36:28 (full data)
- Runtime: 329 s

## Slot calendar and tariff alignment (D1)

- **UTC half-hour slots in year**: 17,520
- **DST dates (local)**: 2013-03-31, 2013-10-27
- **slots per DST date**: 46, 50
- **slots in BST**: 10,080
- **tariff rows never matched (non-existent local times)**: 2013-03-31 01:00:00, 2013-03-31 01:30:00
- **tariff rows matched twice (repeated local hour)**: 2

| tariff | slots |
|---|---|
| High | 788 |
| Low | 1,660 |
| Normal | 15,072 |


## Row funnel, all years


| reason | rows |
|---|---|
| null_string | 5,560 |
| valid | 167,926,914 |

- **rows in**: 167,932,474
- **exact_dup_keys**: 115,453
- **exact_dup_rows_removed**: 115,453
- **conflicting_keys**: 0
- **conflicting_rows_dropped**: 0
- **unique_rows_kept**: 167,811,461

## Row funnel, 2013 (reading intervals starting in local 2013)

- **valid rows in 2013 before dedupe**: 93,087,410
- **exact_dup_keys**: 63,608
- **exact_dup_rows_removed**: 63,608
- **conflicting_keys**: 0
- **conflicting_rows_dropped**: 0
- **unique_rows_kept**: 93,023,802

## Households


| tariff_group | in_raw_files | with_2013_data | keep_80 | keep_90 | keep_95 | all_zero | no_2013_data | dropped_below_90 |
|---|---|---|---|---|---|---|---|---|
| Std | 4,443 | 4,411 | 4,138 | 4,071 | 4,034 | 2 | 32 | 340 |
| ToU | 1,123 | 1,117 | 1,046 | 1,038 | 1,032 | 0 | 6 | 79 |

- Main sample = keep_90. Panel file keeps coverage ≥ 0.8 for robustness runs.
- Main sample, zero readings (kept, D3):

| tariff_group | households | zero_readings | households_gt10pct_zero | all_zero_households |
|---|---|---|---|---|
| Std | 4,071 | 844,081 | 134 | 2 |
| ToU | 1,038 | 191,177 | 38 | 0 |

- **main sample: max kWh in a half-hour**: 10.761

## Output

- **panel rows**: 90,541,747
- **panel households (coverage ≥ 0.80)**: 5,184
- Invariants checked: unique (lclid, ts_start_utc); kWh ≥ 0; tariff ∈ {High, Normal, Low}; no null price; one tariff group per household; every slot priced; DST-day slots Normal.
- Output: `data/processed/panel_2013.parquet`, `households.parquet`, `slot_calendar.parquet`.
