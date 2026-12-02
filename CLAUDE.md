# Who Gains from Dynamic Pricing? — project instructions for Claude Code

## What this project is
Course research project (deadline **Dec 8, 2026**). Using only the UK Power Networks
"SmartMeter Energy Consumption Data in London Households" (Low Carbon London trial),
I estimate (RQ1) how dynamic-tariff (ToU) households change half-hourly use during
High/Low price events, and (RQ2) decompose each ToU household's 2013 bill change into a
**mechanical price-schedule effect** (B − A) and a **behavioural-response component** (C − B).
The full plan is in `docs/study_plan.md`. When the plan and this file disagree, ask me.

## Hard rules
- Use **only** the London Datastore consumption files and the 2013 tariff schedule. No other data.
- Never impute missing readings. Drop missing / duplicate / implausible values and log how many.
- Report only aggregates. Never try to identify or link a household (LCLid) to anything else.
- Do not describe consumption groups as income/class proxies. Low response = constraint, not unwillingness.
- Do not edit anything in `data/raw/`. All derived data goes in `data/interim/` or `data/processed/`.
- Never change a methodological choice in the plan (sample rule, windows, model spec,
  clustering) without stopping and asking me first. Propose; don't decide.
- If a placebo / validation check fails, say so plainly. Do not tune things until it passes.

## Key facts (verify against the files, then keep this list correct)
- Readings are kWh per half-hour. Average kW = 2 × kWh.
- Flat rate 14.228 p/kWh. Dynamic: High 67.20, Normal 11.76, Low 3.99 p/kWh.
- Analysis year: 2013. Sample: households with ≥ 90% of 2013 half-hours present.
- Event = run of consecutive High (or Low) half-hours. Window = event ± 6 h.
  Controls = same clock hours on the 4 nearest event-free days of the same day type.
- Daylight-saving days in 2013: 31 Mar and 27 Oct. Both files still have exactly 48 slots on
  both days (no gap, no repeat), and both days are entirely Normal in the tariff file.
- Bills A, B, C must be computed over exactly the same set of half-hours.

## Raw files (verified 2026-12-02)
- Consumption: `data/raw/LCL-June2015v2_{0..167}.csv`, 168 files, ~8 GB, 167,932,474 data rows,
  5,566 households (1,123 ToU, 4,443 Std). Range 2011-11-23 09:00 → 2014-02-28 00:00.
  Households are split across adjacent files (167 span two files), so always read all files together.
- Columns (exact header): `LCLid`, `stdorToU` (`Std` | `ToU`), `DateTime`, `KWH/hh (per half hour) `
  ← note the **trailing space** in the last name. CRLF line endings.
- `DateTime` is text `YYYY-MM-DD HH:MM:SS.0000000` (7 fractional digits, always zero; `%f` won't
  parse it, so parse the first 19 chars). No timezone marker.
- kWh values are space-padded (`" 0.073 "`); trim before casting. 0 ≤ kWh ≤ 10.761. About 1.0 M values carry float32 artefacts in the CSV text itself
  (e.g. `1.4529999`, `10.7609997`), all within 1e-6 of 3 dp; they are kept as parsed (not rounded).
- Oddities: 5,560 rows have kWh = the string `Null`. Each one is a single row per household, at an
  **off-grid** timestamp (e.g. 12:32:41). These are the only off-grid timestamps; 5 households consist
  of only that row. 115,453 duplicate (LCLid, DateTime) keys, always an exact duplicate (same kWh),
  clustered on particular midnights (extract-batch artefact). 2.0 M zero readings (2013: 2 all-zero
  Std households; 50 ToU / 175 Std households have >10% zeros). A household's tariff group never changes.
- Tariff: `data/raw/Tariffs.xlsx`, Sheet1 only (Sheet2/3 empty). Columns `TariffDateTime` (Excel
  datetime), `Tariff` ∈ {High, Normal, Low}. 17,520 rows = full 2013 half-hour grid, no gaps or dups.
  Shares: Normal 86.0%, Low 9.5%, High 4.5%. 69 High events (6–48 slots), 92 Low events (4–60 slots),
  almost all starting on a 3-hour grid (02, 05, 08 … 23 h); 5 start
  at 07:00 or 10:00 local (29 Jan, 9 Feb, 21 Mar). 46 events cross midnight; 51 times a High and a
  Low event are back-to-back with no Normal slot between them.
- **Clock mismatch (evidence: ToU/Std ratio jump at event edges).** The ratio drops at tariff
  start +1 slot in GMT months, but at start −1 slot in BST months (same pattern at event ends and for
  Low). So the **consumption timestamps are UTC (GMT all year) and probably mark the END of the
  half-hour**, while the **tariff timestamps are London local time and mark the START**.
  A naive join on the timestamp would put every Mar 31–Oct 26 event one hour off. See decision D1.
- 2013 coverage before cleaning (distinct on-grid non-null slots ≥ 90% of 17,520): 1,038 / 1,117 ToU
  and 4,071 / 4,411 Std households. Preliminary; recompute after cleaning.

## Decisions approved by the user (2026-12-02); these are part of the plan now
- **D1 Clock alignment.** A reading stamped `ts` (UTC) covers the interval [ts − 30 min, ts).
  Convert its start, `ts − 30 min`, from UTC to Europe/London local time and join it to the tariff slot
  with that `TariffDateTime`. Keep the UTC interval start as the canonical key for everything else
  (no duplicate or missing slots). On 27 Oct both 01:00 and 01:30 local occur twice, and 31 Mar
  01:00–01:59 local does not exist; all of these are Normal, so map them by local wall-clock time and
  assert that the tariff is Normal. Write a test for both DST days and for one GMT and one BST event edge.
- **D2 Duplicates.** Exact duplicate (LCLid, ts, kWh) rows: keep one copy and log the count. If a
  duplicate key ever has conflicting kWh, drop all copies of that key and log it (none seen in the raw data).
- **D3 Implausible values.** For now drop only `Null`, non-numeric, negative and off-grid readings.
  Keep high values (max 10.761) and zeros, including all-zero / mostly-zero households. Log how many of
  each there are so the choice can be revisited.
- **D4 Overlapping event windows** (26 of 69 High and 47 of 92 Low events have another event within
  ±6 h). The approach is standard practice for multiple events per unit:
  - Pooled DiD (β_H, β_L): every half-hour is labelled by its own tariff, and High and Low enter
    jointly, so overlap needs no special handling. The analysis sample is the *union* of all event
    windows plus control-day hours, with each (LCLid, slot) included once.
  - Event study: Schmidheiny & Siegloch (2023, *J. Appl. Econometrics*) distributed-lag spec, i.e. one
    set of relative-time dummies (−12…+12 half-hours from event start/end) per event, allowed to be
    "on" at the same time, so overlapping effects are separated rather than mis-attributed.
  - Robustness: a "clean-window" stacked event study using only events with no other event within
    ±6 h (43 High, 45 Low), with event-specific fixed effects (Cengiz et al. 2019 stacking).
  - Control days must be free of *any* High/Low slot in the matched clock hours.

## Decisions approved with the stage 5.1–5.3 plan (2026-12-02)
- **D5 Day type.** `weekend` = Sat, Sun and the eight 2013 England & Wales bank holidays (listed in
  config); everything else is `weekday`.
- **D6 Clock.** Hour-of-day, slot-of-day, day type, date (also for date clustering) and control-day
  matching all use **London local** time. UTC interval start `ts_start_utc` is the storage/join key.
- **D7 Coverage.** Valid unique readings after cleaning (zeros count as present) ÷ 17,520.
  `panel_2013.parquet` keeps coverage ≥ 0.80; the main sample filters to ≥ 0.90.
- **D8 Control days.** Search ±28 days; ties → earlier date; DST dates (31 Mar, 27 Oct) are never
  control dates; "event-free" means only the matched clock-hours are free; if fewer than 4 are found,
  keep those found and log it.
- **D9 Window.** [event start − 6 h, event end + 6 h) in elapsed time, end = first slot after the event.
- **D10 EDA sample.** EDA runs on the ≥ 90 % analysis sample (the coverage plot uses all households).
- **D11** Study-plan §4 corrected to 5,566 households (wording only).

## Stack and layout
- Python 3.11+, DuckDB + Parquet for data, pandas/polars for small frames,
  `pyfixest` for fixed-effects OLS with two-way clustering (household, date),
  scikit-learn / LightGBM for the usual-consumption model, matplotlib for figures.
- Layout:
  - `src/` — pipeline modules, one per stage: `ingest.py`, `clean.py`, `events.py`,
    `eda.py`, `rq1_did.py`, `rq1_eventstudy.py`, `baseline_model.py`, `rq2_bills.py`, `robustness.py`
  - `tests/` — pytest; small synthetic fixtures, never the full dataset
  - `outputs/tables/`, `outputs/figures/`, `outputs/logs/`
  - `config.yaml` — every tunable number (thresholds, windows, prices, seeds) lives here
  - `Makefile` (or `run_all.py`) — one command reproduces everything from raw files
- Fixed random seeds everywhere. Each stage reads its inputs from disk and writes outputs to disk.

## How to work
- Commit after each stage, but never run `git push`. I review and push myself.
- One stage per session. Start each stage in plan mode, show me the plan, wait for approval.
- Develop on a small household sample (e.g. 200 households, set in config), run on the full data only once tests pass.
- Every stage must write a short log to `outputs/logs/<stage>.md`: row counts in/out,
  households kept/dropped and why, and the key numbers produced.
- Add `assert`s for invariants (no duplicate (LCLid, timestamp); prices only in {High, Normal, Low};
  bills over identical half-hours; kWh ≥ 0).
- Write a pytest for each non-trivial function, especially: event grouping, control-day selection,
  DST alignment, bill A/B/C arithmetic (hand-computed toy example).
- Commit after each stage with a clear message. Don't commit data files.
- When a stage is done, summarise: what was produced, the headline numbers, anything surprising,
  and any decision you had to make that the plan didn't cover.

## Definition of done for the whole project
- `make all` runs end to end from raw files.
- RQ1: β_H, β_L with two-way clustered SEs, placebo-event result, event-study figure,
  comparison to Bañales et al. (−4.6% High, +5.7% Low).
- RQ2: per-household A, B, C; distributions of (B−A), (C−B), (C−A); scatter of (C−B) vs (B−A);
  household-bootstrap CIs; flat-tariff false-response check; agreement with RQ1.
- README explaining how to reproduce, every cleaning decision, and limitations.
