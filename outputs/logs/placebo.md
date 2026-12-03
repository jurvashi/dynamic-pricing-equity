# Stage log: placebo

- Run: 2026-12-03T11:53:51 (full data)
- Runtime: 116 s

## Placebo events (D16: one demand-matched fake twin per real event)


| type | real_events | placebo_events | mean_abs_delta_days | mean_demand_gap_kwh | mean_demand_real | mean_demand_placebo |
|---|---|---|---|---|---|---|
| High | 69 | 66 | 89.2273 | 0.00484766 | 0.224531 | 0.223595 |
| Low | 92 | 84 | 118.857 | 0.00741476 | 0.222488 | 0.220974 |

- **real events without a placebo twin**: 11
- **mean Std demand on all days without an event start (kWh/hh-half-hour)**: 0.211867
- Demand = mean kWh per household-half-hour, Std group (flat tariff), main sample.

## Placebo control days (same rules as real events, also avoiding real windows)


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


## Placebo window slots


| type | is_control | fake_tariff | slots |
|---|---|---|---|
| High | False | High | 740 |
| High | False | Normal | 1,584 |
| High | True | Normal | 4,338 |
| Low | False | Low | 1,474 |
| Low | False | Normal | 2,016 |
| Low | True | Normal | 6,204 |

- Checked: no placebo or placebo-control slot lies in a real event's ±window; all have real tariff Normal.
