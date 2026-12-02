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
- Daylight-saving days in 2013: 31 Mar and 27 Oct. Check timestamp alignment with the tariff file on both.
- Bills A, B, C must be computed over exactly the same set of half-hours.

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
