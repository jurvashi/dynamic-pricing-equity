# Stage log: events_w3

- Run: 2026-12-10T12:06:07 (SAMPLE (demonstration only, not the study's findings))
- Runtime: 5 s

## Events


| type | events | event_days | min_slots | median_slots | max_slots | crosses_midnight | weekend | bst | clean_window |
|---|---|---|---|---|---|---|---|---|---|
| High | 69 | 69 | 6 | 12 | 48 | 9 | 24 | 32 | 43 |
| Low | 92 | 72 | 4 | 12 | 60 | 37 | 28 | 38 | 47 |

- **back-to-back event pairs (no Normal slot between)**: 51
- **events overlapping another event's ±3h window**: 71
- **event windows truncated at year edge**: 0

## Control days (4 nearest within ±28 d; same day type on every date of the window; outside every event's ±window; DST dates excluded)


| type | n_controls | events |
|---|---|---|
| High | 1 | 1 |
| High | 2 | 1 |
| High | 3 | 3 |
| High | 4 | 64 |
| Low | 2 | 3 |
| Low | 3 | 5 |
| Low | 4 | 84 |

- **mean |delta_days|**: 6.9168
- **max |delta_days|**: 28
- **events with fewer than 4 controls**: 13

## Window slots


| type | is_control | phase | slots |
|---|---|---|---|
| High | False | event | 788 |
| High | False | post | 414 |
| High | False | pre | 414 |
| High | True | event | 2,996 |
| High | True | post | 1,608 |
| High | True | pre | 1,608 |
| Low | False | event | 1,660 |
| Low | False | post | 552 |
| Low | False | pre | 552 |
| Low | True | event | 6,424 |
| Low | True | post | 2,142 |
| Low | True | pre | 2,142 |

- **window hours**: 3
- **event-window half-hours (union)**: 3,762
- Outputs: `events_w3.parquet`, `control_days_w3.parquet`, `window_slots_w3.parquet` (slot level; join to panel on ts_start_utc).
