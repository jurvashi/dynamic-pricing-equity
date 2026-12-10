# Stage log: placebo

- Run: 2026-12-10T12:06:02 (SAMPLE (demonstration only, not the study's findings))
- Runtime: 165 s

## Primary placebo set (D16: one demand-matched fake twin per real event) -> placebo_*.parquet


| type | real_events | placebo_events | mean_abs_delta_days | mean_demand_gap_kwh | mean_demand_real | mean_demand_placebo |
|---|---|---|---|---|---|---|
| High | 69 | 63 | 112.54 | 0.00406715 | 0.228889 | 0.227231 |
| Low | 92 | 85 | 101.259 | 0.0093204 | 0.229084 | 0.226831 |

- **real events without a placebo twin**: 13

**Control days per placebo event** (same rules as real events, also avoiding real and fake windows)

| type | n_controls | events |
|---|---|---|
| High | 0 | 23 |
| High | 1 | 5 |
| High | 2 | 3 |
| High | 3 | 6 |
| High | 4 | 26 |
| Low | 0 | 38 |
| Low | 1 | 7 |
| Low | 2 | 8 |
| Low | 3 | 9 |
| Low | 4 | 23 |


**Placebo window slots**

| type | is_control | fake_tariff | slots |
|---|---|---|---|
| High | False | High | 704 |
| High | False | Normal | 1,512 |
| High | True | Normal | 4,530 |
| Low | False | Low | 1,492 |
| Low | False | Normal | 2,040 |
| Low | True | Normal | 5,262 |


## Sensitivity set (D17: twin must have at least one control day) -> placebo_req_*.parquet


| type | real_events | placebo_events | mean_abs_delta_days | mean_demand_gap_kwh | mean_demand_real | mean_demand_placebo |
|---|---|---|---|---|---|---|
| High | 69 | 51 | 101.882 | 0.00641768 | 0.227094 | 0.223925 |
| Low | 92 | 51 | 95.4314 | 0.00816803 | 0.218876 | 0.21573 |

- **real events without a placebo twin**: 59

**Control days per placebo event** (same rules as real events, also avoiding real and fake windows)

| type | n_controls | events |
|---|---|---|
| High | 1 | 3 |
| High | 2 | 5 |
| High | 3 | 7 |
| High | 4 | 36 |
| Low | 1 | 5 |
| Low | 2 | 6 |
| Low | 3 | 7 |
| Low | 4 | 33 |


**Placebo window slots**

| type | is_control | fake_tariff | slots |
|---|---|---|---|
| High | False | High | 572 |
| High | False | Normal | 1,224 |
| High | True | Normal | 6,132 |
| Low | False | Low | 868 |
| Low | False | Normal | 1,224 |
| Low | True | Normal | 6,624 |


## Notes

- **mean Std demand on all days without an event start (kWh/hh-half-hour)**: 0.217661
- Demand = mean kWh per household-half-hour, Std group (flat tariff), main sample.
- Control days follow D8/D12 and also avoid real windows and all fake windows of the same set.
- Checked: no placebo or placebo-control slot lies in a real event's ±window; all have real tariff Normal.
- D17 set: each accepted twin reserves its nearest control during selection; asserted n_controls >= 1.
