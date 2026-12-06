# Stage log: clean

- Run: 2026-12-05T20:09:17 (SAMPLE (demonstration only, not the study's findings))
- Runtime: 3 s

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
| valid | 876,417 |

- **rows in**: 876,417
- **exact_dup_keys**: 600
- **exact_dup_rows_removed**: 600
- **conflicting_keys**: 0
- **conflicting_rows_dropped**: 0
- **unique_rows_kept**: 875,817

## Row funnel, 2013 (reading intervals starting in local 2013)

- **valid rows in 2013 before dedupe**: 876,417
- **exact_dup_keys**: 600
- **exact_dup_rows_removed**: 600
- **conflicting_keys**: 0
- **conflicting_rows_dropped**: 0
- **unique_rows_kept**: 875,817

## Households


| tariff_group | in_raw_files | with_2013_data | keep_80 | keep_90 | keep_95 | all_zero | no_2013_data | dropped_below_90 |
|---|---|---|---|---|---|---|---|---|
| Std | 25 | 25 | 25 | 25 | 25 | 0 | 0 | 0 |
| ToU | 25 | 25 | 25 | 25 | 25 | 0 | 0 | 0 |

- Main sample = keep_90. Panel file keeps coverage ≥ 0.8 for robustness runs.
- Main sample, zero readings (kept, D3):

| tariff_group | households | zero_readings | households_gt10pct_zero | all_zero_households |
|---|---|---|---|---|
| Std | 25 | 3,366 | 1 | 0 |
| ToU | 25 | 8,454 | 1 | 0 |

- **main sample: max kWh in a half-hour**: 4.477

## Output

- **panel rows**: 875,817
- **panel households (coverage ≥ 0.80)**: 50
- Invariants checked: unique (lclid, ts_start_utc); kWh ≥ 0; tariff ∈ {High, Normal, Low}; no null price; one tariff group per household; every slot priced; DST-day slots Normal.
- Output: `data/processed/sample/panel_2013.parquet`, `households.parquet`, `slot_calendar.parquet`.
