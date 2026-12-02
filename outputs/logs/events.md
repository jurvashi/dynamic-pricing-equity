# Stage log: events

- Run: 2026-12-02T12:53:53 (full data)
- Runtime: 5 s

## Events


| type | events | event_days | min_slots | median_slots | max_slots | crosses_midnight | weekend | bst | clean_window |
|---|---|---|---|---|---|---|---|---|---|
| High | 69 | 69 | 6 | 12 | 48 | 9 | 24 | 32 | 43 |
| Low | 92 | 72 | 4 | 12 | 60 | 37 | 28 | 38 | 45 |

- **back-to-back event pairs (no Normal slot between)**: 51
- **events overlapping another event's ±6h window**: 73
- **event windows truncated at year edge**: 0

## Control days (4 nearest, same day type, ±28 d, matched clock-hours event-free, DST dates excluded)


| type | n_controls | events |
|---|---|---|
| High | 2 | 1 |
| High | 4 | 68 |
| Low | 3 | 2 |
| Low | 4 | 90 |

- **mean |delta_days|**: 4.97031
- **max |delta_days|**: 28
- **events with fewer than 4 controls**: 3

## Window slots


| type | is_control | phase | slots |
|---|---|---|---|
| High | False | event | 788 |
| High | False | post | 828 |
| High | False | pre | 828 |
| High | True | event | 3,104 |
| High | True | post | 3,288 |
| High | True | pre | 3,288 |
| Low | False | event | 1,660 |
| Low | False | post | 1,104 |
| Low | False | pre | 1,104 |
| Low | True | event | 6,610 |
| Low | True | post | 4,392 |
| Low | True | pre | 4,392 |

- Outputs: `events.parquet`, `control_days.parquet`, `window_slots.parquet` (slot level; join to panel on ts_start_utc).
