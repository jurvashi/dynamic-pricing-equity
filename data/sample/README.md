# Demonstration sample (data/sample/)

> **For demonstration only.** Results computed from this sample are **not** the study's findings.
> The study's results come from the full data (1,038 ToU and 4,071 Std households) and are in
> `outputs/tables`, `outputs/figures` and `report.ipynb`.

## What is here

| File | Contents |
|---|---|
| `LCL-sample-2013.csv.gz` | Raw half-hourly readings for **50 households** (25 dynamic-tariff "ToU", 25 flat-tariff "Std"), all readings stamped in 2013 (2013-01-01 00:30 to 2014-01-01 00:00 UTC; each stamp marks the end of its half-hour). 876,417 rows, the same header and format as the original files (CRLF, space-padded kWh, `Null` rows and exact duplicates kept). gzip-compressed. |
| `Tariffs.xlsx` | The 2013 dynamic-tariff schedule (High / Normal / Low per half-hour), copied unchanged from the original release. |

The households were drawn at random (seed 20131, `src/sample.py`) from those with at least 90 % of 2013's
half-hours present; their lines were copied byte for byte from the original CSV files.

## How to use it

```bash
make sample     # whole pipeline on this sample, about 10 minutes, about 1 GB RAM
```

Every output goes to a `sample/` subfolder (`data/interim/sample`, `data/processed/sample`,
`outputs/{tables,figures,logs,notebooks}/sample`), so the full-data results are never overwritten.

## Why sample results differ from the study

With 25 households per group the estimates are very noisy, and pass/fail checks can come out
differently. For example, the RQ1 placebo check **passes** on this sample, but **fails** on the full data,
which is why the study reports its RQ1 and RQ2 results as associations. Read sample outputs only as a
demonstration that the code runs end to end.

## Source and licence

SmartMeter Energy Consumption Data in London Households, UK Power Networks (Low Carbon London project),
published on the [London Datastore](https://data.london.gov.uk/dataset/smartmeter-energy-consumption-data-in-london-households-vqm0d)
under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This sample is a subset (selected
households and dates) of that dataset; no values were changed. Household identifiers are the
pseudonymous IDs of the original release.
