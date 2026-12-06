# Stage log: ingest

- Run: 2026-12-05T20:15:50 (full data)
- Runtime: 72 s

## Consumption CSVs

- **files**: 168
- Header identical in every file (incl. trailing space in the kWh column name).
- **data lines in files (independent count)**: 167,932,474
- **rows written**: 167,932,474
- All timestamps have fractional part `.0000000`.

| tariff_group | rows | households |
|---|---|---|
| Std | 134,148,703 | 4,443 |
| ToU | 33,783,771 | 1,123 |

- **households**: 5,566
- **households with more than one tariff_group**: 0
- **first timestamp**: 2011-11-23 09:00:00
- **last timestamp**: 2014-02-28 00:00:00
- **kWh = 'Null' string**: 5,560
- **kWh non-numeric (other than 'Null')**: 0
- **off-grid timestamps (not :00/:30)**: 5,560
- **min kWh**: 0
- **max kWh**: 10.761
- Output: `data/interim/readings_raw.parquet` (no rows dropped at this stage).

## Tariff schedule

- **rows**: 17,520
- **range**: 2013-01-01 00:00:00 → 2013-12-31 23:30:00 (London local, slot start)

| tariff | slots | share |
|---|---|---|
| Normal | 15,072 | 0.860274 |
| Low | 1,660 | 0.0947489 |
| High | 788 | 0.0449772 |

- Sheet2/Sheet3 empty; grid complete at 30 min; labels exactly {High, Normal, Low}.
- Output: `data/interim/tariff_2013.parquet`.
