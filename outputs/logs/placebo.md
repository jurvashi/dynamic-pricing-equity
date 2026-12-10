# Stage log: placebo

- Run: 2026-12-10T10:41:10 (full data)
- Runtime: 268 s

## Primary placebo set (D16: one demand-matched fake twin per real event) -> placebo_*.parquet


| type | real_events | placebo_events | mean_abs_delta_days | mean_demand_gap_kwh | mean_demand_real | mean_demand_placebo |
|---|---|---|---|---|---|---|
| High | 69 | 66 | 89.2273 | 0.00484766 | 0.224531 | 0.223595 |
| Low | 92 | 84 | 118.857 | 0.00741476 | 0.222488 | 0.220974 |

- **real events without a placebo twin**: 11

**Control days per placebo event** (same rules as real events, also avoiding real and fake windows)

| type | n_controls | events |
|---|---|---|
| High | 0 | 26 |
| High | 1 | 6 |
| High | 2 | 5 |
| High | 3 | 6 |
| High | 4 | 23 |
| Low | 0 | 36 |
| Low | 1 | 7 |
| Low | 2 | 3 |
| Low | 3 | 8 |
| Low | 4 | 30 |


**Placebo window slots**

| type | is_control | fake_tariff | slots |
|---|---|---|---|
| High | False | High | 740 |
| High | False | Normal | 1,584 |
| High | True | Normal | 4,338 |
| Low | False | Low | 1,474 |
| Low | False | Normal | 2,016 |
| Low | True | Normal | 6,204 |


## Sensitivity set (D17: twin must have at least one control day) -> placebo_req_*.parquet


| type | real_events | placebo_events | mean_abs_delta_days | mean_demand_gap_kwh | mean_demand_real | mean_demand_placebo |
|---|---|---|---|---|---|---|
| High | 69 | 52 | 69.0192 | 0.006546 | 0.220346 | 0.216038 |
| Low | 92 | 54 | 108.204 | 0.00684183 | 0.211992 | 0.208674 |

- **real events without a placebo twin**: 55

**Control days per placebo event** (same rules as real events, also avoiding real and fake windows)

| type | n_controls | events |
|---|---|---|
| High | 1 | 5 |
| High | 2 | 4 |
| High | 3 | 6 |
| High | 4 | 37 |
| Low | 1 | 7 |
| Low | 2 | 7 |
| Low | 3 | 4 |
| Low | 4 | 36 |


**Placebo window slots**

| type | is_control | fake_tariff | slots |
|---|---|---|---|
| High | False | High | 572 |
| High | False | Normal | 1,248 |
| High | True | Normal | 6,188 |
| Low | False | Low | 874 |
| Low | False | Normal | 1,296 |
| Low | True | Normal | 6,826 |


## Notes

- **mean Std demand on all days without an event start (kWh/hh-half-hour)**: 0.211867
- Demand = mean kWh per household-half-hour, Std group (flat tariff), main sample.
- Control days follow D8/D12 and also avoid real windows and all fake windows of the same set.
- Checked: no placebo or placebo-control slot lies in a real event's ±window; all have real tariff Normal.
- D17 set: each accepted twin reserves its nearest control during selection; asserted n_controls >= 1.
