# Stage log: events

- Run: 2026-12-10T12:03:16 (SAMPLE (demonstration only, not the study's findings))
- Runtime: 5 s

## Events


| type | events | event_days | min_slots | median_slots | max_slots | crosses_midnight | weekend | bst | clean_window |
|---|---|---|---|---|---|---|---|---|---|
| High | 69 | 69 | 6 | 12 | 48 | 9 | 24 | 32 | 43 |
| Low | 92 | 72 | 4 | 12 | 60 | 37 | 28 | 38 | 45 |

- **back-to-back event pairs (no Normal slot between)**: 51
- **events overlapping another event's ±6h window**: 73
- **event windows truncated at year edge**: 0

## Control days (4 nearest within ±28 d; same day type on every date of the window; outside every event's ±window; DST dates excluded)


| type | n_controls | events |
|---|---|---|
| High | 1 | 1 |
| High | 2 | 4 |
| High | 3 | 5 |
| High | 4 | 59 |
| Low | 1 | 2 |
| Low | 2 | 8 |
| Low | 3 | 7 |
| Low | 4 | 75 |

- **mean |delta_days|**: 8.49917
- **max |delta_days|**: 28
- **events with fewer than 4 controls**: 27

## Window slots


| type | is_control | phase | slots |
|---|---|---|---|
| High | False | event | 788 |
| High | False | post | 828 |
| High | False | pre | 828 |
| High | True | event | 2,906 |
| High | True | post | 3,120 |
| High | True | pre | 3,120 |
| Low | False | event | 1,660 |
| Low | False | post | 1,104 |
| Low | False | pre | 1,104 |
| Low | True | event | 5,920 |
| Low | True | post | 4,068 |
| Low | True | pre | 4,068 |

- **window hours**: 6
- **event-window half-hours (union)**: 5,040
- Outputs: `events.parquet`, `control_days.parquet`, `window_slots.parquet` (slot level; join to panel on ts_start_utc).
