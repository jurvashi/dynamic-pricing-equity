# Stage log: ingest

- Run: 2026-12-14T14:21:08 (SAMPLE (demonstration only, not the study's findings))
- Runtime: 4 s

## Consumption CSVs

- **files**: 1
- Header identical in every file (incl. trailing space in the kWh column name).
- **data lines in files (independent count)**: 876,417
- **rows written**: 876,417
- All timestamps have fractional part `.0000000`.

| tariff_group | rows | households |
|---|---|---|
| Std | 438,201 | 25 |
| ToU | 438,216 | 25 |

- **households**: 50
- **households with more than one tariff_group**: 0
- **first timestamp**: 2013-01-01 00:30:00
- **last timestamp**: 2014-01-01 00:00:00
- **kWh = 'Null' string**: 0
- **kWh non-numeric (other than 'Null')**: 0
- **off-grid timestamps (not :00/:30)**: 0
- **min kWh**: 0
- **max kWh**: 4.477
- Output: `data/interim/sample/readings_raw.parquet` (no rows dropped at this stage).

## Tariff schedule

- **rows**: 17,520
- **range**: 2013-01-01 00:00:00 → 2013-12-31 23:30:00 (London local, slot start)

| tariff | slots | share |
|---|---|---|
| Normal | 15,072 | 0.860274 |
| Low | 1,660 | 0.0947489 |
| High | 788 | 0.0449772 |

- Sheet2/Sheet3 empty; grid complete at 30 min; labels exactly {High, Normal, Low}.
- Output: `data/interim/sample/tariff_2013.parquet`.
