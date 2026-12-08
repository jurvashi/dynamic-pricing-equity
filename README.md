# Who Gains from Dynamic Pricing?

Household responses to price events and their bill consequences in the Low Carbon London smart-meter trial, 2013.
**Author:** Urvashi Jha · December 2026

## Abstract

Dynamic electricity tariffs reward households that can move their use and may cost those that cannot. Using half-hourly smart-meter data from the Low Carbon London trial (2013; 1,038 dynamic-tariff and 4,071 flat-tariff households), I ask how dynamic-tariff households changed their use during price events, and what that meant for their bills. A difference-in-differences model, comparing each household with its own routine and with flat-tariff households, finds use 6.5 % lower during High-price and 5.8 % higher during Low-price half-hours. A placebo test with a pass rule fixed in advance failed narrowly, so these are associations, not causal effects. There is no evidence that the High-price reduction reappeared in the six hours around events. Using a per-household model of usual use to split each bill change, 84 % of dynamic-tariff households paid less than on the flat tariff, on average £13.14 a year: £6.10 from the price schedule itself and £7.03 from the behavioural component. Households whose usual use falls heavily in the evening peak gained least; on average, the schedule alone raised their bill. The main estimates keep their sign and significance under 80 % and 95 % coverage rules and a ±3 h event window.

**Main report:** [report.ipynb](report.ipynb) ([PDF](pdf/report.pdf))

> **All results are associations, not causal effects.** Households chose to join the dynamic tariff, and the RQ1 placebo test, whose pass rule was fixed in advance, failed (fake Low-price events showed a small but significant ToU–Std difference).

---

## Headline results

**Sample:** 2013, households with at least 90 % of the year's half-hours recorded. That is 1,038 ToU households and 4,071 flat-tariff ("Std") households, 72–89 M half-hourly readings depending on the analysis.

### RQ1: do ToU households respond to price events? ([notebook 02](notebooks/02_rq1_did.ipynb), [notebook 03](notebooks/03_rq1_eventstudy.ipynb))

| Hypothesis | Result |
|---|---|
| **H1a.** Less use during High-price half-hours | **Supported (association):** −6.5 % (95 % CI −7.7 to −5.3); Bañales et al. found −4.6 % |
| **H1b.** More use during Low-price half-hours | **Supported (association):** +5.8 % (+4.1 to +7.7); Bañales et al. found +5.7 % |
| **H1c.** High-price use moves to the hours just before and after | **Not supported:** −0.042 kWh per household per event over the ±6 h (CI −0.084 to +0.000); clean events +0.010 (−0.015 to +0.035) |

The placebo test failed narrowly (fake Low events: −0.00203 kWh per half-hour, p = 0.0498), so these are associations. ToU use is also lower in the 6 h before Low events (−0.050 kWh, CI −0.071 to −0.029). This could be anticipation (holding use back for the cheap period) or a pre-trend; the design cannot tell which.

### RQ2: who gains on the dynamic tariff? ([notebook 04](notebooks/04_baseline_model.ipynb), [notebook 05](notebooks/05_rq2_bills.ipynb))

Each ToU household's bill change is split into a **price-schedule effect** (usual use at dynamic vs flat prices, B − A) and a **behavioural component** (actual vs usual use at dynamic prices, C − B).

| Hypothesis | Result (£ per household per year, 95 % CI) |
|---|---|
| **H2a.** Most pay less, mostly because of the price schedule | **Partly supported:** 84 % pay less, on average −£13.14 (−14.37 to −11.97). But the schedule (−£6.10) is only 46 % of the saving. |
| **H2b.** Behavioural savings are small and concentrated in a few households | **Not supported:** −£7.03 (−7.95 to −6.13), about half the saving, and no more concentrated than model noise. |
| **H2c.** Some households lose despite responding, because their routine falls in High-price times | **Inconclusive:** 16 % pay more, but per-household behavioural components are too noisy to test this. |

A placebo-window check (added after results) found no sign that the behavioural component is model bias: +£0.13 (CI −0.59 to +0.82).

**Robustness** ([notebook 06](notebooks/06_robustness.ipynb)): all headline estimates keep their sign and significance with 80 % or 95 % coverage and with a ±3 h event window.

---

## How to reproduce

There are two ways to run the code.

| | Full data (the study's results) | Bundled sample (demonstration only) |
|---|---|---|
| Input | 168 raw CSV files + `Tariffs.xlsx`, downloaded to `data/raw/` (about 8 GB) | `data/sample/` in this repo: 50 households (25 ToU, 25 Std), 2013, 3.8 MB |
| Command | `make all` | `make sample` |
| Runtime | about 1.5 h with the machine awake | about 10 min |
| Memory | about 12 GB RAM (peak 11.5 GB); a 16 GB machine is enough | about 1 GB |
| Outputs | `outputs/{tables,figures,logs}/`, notebooks executed in place | the same folders with a `sample/` subfolder; nothing full-data is overwritten |

> **Sample results are for demonstration only and are not the study's findings.** With 25 households per group the estimates are very noisy, and checks can come out differently (for example, the RQ1 placebo passes on the sample but fails on the full data). See [data/sample/README.md](data/sample/README.md).

**Requirements:** Python 3.11+ (developed on 3.14), macOS or Linux, `make`.

1. **Set up the environment:**
   ```bash
   python3 -m venv .venv
   .venv/bin/pip install -r requirements-lock.txt     # exact versions used; requirements.txt has the unpinned list
   ```
2. **Try the sample:** `make sample`. It runs the tests, then every stage on `data/sample/`.
3. **Full run.** Download from the [London Datastore dataset page](https://data.london.gov.uk/dataset/smartmeter-energy-consumption-data-in-london-households-vqm0d):
   * the 168 partitioned CSV files `LCL-June2015v2_0.csv` … `LCL-June2015v2_167.csv`;
   * the tariff file `Tariffs.xlsx`.

   Put them in `data/raw/` (nothing there is ever modified), then:
   ```bash
   caffeinate -i make all     # macOS: keeps the machine awake. On Linux just `make all`.
   ```

   | Stage (`make` target) | What it does | Time (full data) | Peak RAM |
   |---|---|---|---|
   | `test` | pytest for `src/` | seconds | small |
   | `preprocessing` | [00_preprocessing.ipynb](notebooks/00_preprocessing.ipynb) runs and documents the `src/` modules: ingest, clean, events, placebo, ±3 h events | about 13 min | DuckDB limit 9 GB |
   | `eda` | [01_eda.ipynb](notebooks/01_eda.ipynb) | under 1 min | small |
   | `rq1_did` | [02_rq1_did.ipynb](notebooks/02_rq1_did.ipynb) | about 14 min | 11.5 GB |
   | `rq1_es` | [03_rq1_eventstudy.ipynb](notebooks/03_rq1_eventstudy.ipynb) | about 20 min awake* | 9.6 GB |
   | `baseline` | [04_baseline_model.ipynb](notebooks/04_baseline_model.ipynb) | about 10 min | 3.1 GB |
   | `rq2_bills` | [05_rq2_bills.ipynb](notebooks/05_rq2_bills.ipynb) | about 1 min | 2.3 GB |
   | `rq2_placebo` | [05b_rq2_placebo_windows.ipynb](notebooks/05b_rq2_placebo_windows.ipynb) | about 6 min | 3.3 GB |
   | `robustness` | [06_robustness.ipynb](notebooks/06_robustness.ipynb) | about 18 min | 11.0 GB |
   | `figures` | [07_figures.ipynb](notebooks/07_figures.ipynb) | seconds | small |

   \*The committed event-study run took 10 h of wall-clock time because the machine slept. Keep it awake.

   [report.ipynb](report.ipynb) only reads the outputs, so it runs in seconds (`SAMPLE=1` makes it read the sample outputs). PDFs of the report and every notebook are in [pdf/](pdf/) (`make pdf`).
4. **Development run.** `DEV=1 make …` uses a fixed 200-household subset of the full data and writes to `*/dev/` folders.

Every tunable number (prices, thresholds, windows, seeds) is in [config.yaml](config.yaml). Derived data (`data/interim/`, `data/processed/`) are not committed.

### Layout

```
report.ipynb  the main report (loads results from outputs/)
notebooks/    00_preprocessing (helper notebook for src/), then one self-contained notebook per analysis stage
src/          data processing (ingest, clean, events, placebo, sample), tested by tests/
data/sample/  50-household demonstration sample (CC BY 4.0)
outputs/      tables/, figures/, logs/ (full data); */sample/ holds the sample run's outputs
pdf/          PDFs of the report and all notebooks
docs/         study plan and the running list of limitations
config.yaml   every tunable number
Makefile      `make all` (full data) and `make sample` (demonstration)
```

---

## Data, licence and attribution

**Dataset.** [SmartMeter Energy Consumption Data in London Households](https://data.london.gov.uk/dataset/smartmeter-energy-consumption-data-in-london-households-vqm0d), published by [UK Power Networks](https://www.ukpowernetworks.co.uk/) on the [London Datastore](https://data.london.gov.uk/about/) (Greater London Authority). It comes from the [Low Carbon London](https://innovation.ukpowernetworks.co.uk/projects/low-carbon-london/) project (2010–2014). The release contains:
* half-hourly electricity readings (kWh) for 5,566 London households, from 23 Nov 2011 to 28 Feb 2014: 167,932,474 rows in 168 CSV files, about 8 GB;
* columns: pseudonymous household ID (`LCLid`), tariff group (`Std` = flat 14.228 p/kWh, `ToU` = dynamic), timestamp and reading;
* `Tariffs.xlsx`, the 2013 dynamic-price schedule: High 67.20, Normal 11.76 and Low 3.99 p/kWh for each half-hour.

No other data source is used.

**Licence.** The data are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/), as stated on the dataset page. They may be shared and adapted with attribution.

> **Attribution:** UK Power Networks. (2014). *SmartMeter energy consumption data in London households* [Data set]. London Datastore. https://data.london.gov.uk/dataset/smartmeter-energy-consumption-data-in-london-households-vqm0d. Licensed under CC BY 4.0. The sample in `data/sample/` is a subset (50 households, 2013) of this dataset; no values were changed.

The full raw data are not redistributed here; download them from the dataset page.

**Ethics.**
* Half-hourly readings can reveal when people are home, asleep or away. Household IDs are pseudonymous; only aggregates are reported, and no attempt is made to link households to any other data.
* Results describe consumption patterns, not income or social class. A small response is read as a sign of constraint, not unwillingness.

---

## Cleaning and alignment decisions

All counts are logged in `outputs/logs/clean.md` and `outputs/logs/events.md`.

* **`Null` readings** (5,560, all at off-grid timestamps): dropped.
* **Exact duplicates** (115,453 rows): one copy kept.
* **Zeros and high values** (up to 10.76 kWh per half-hour): kept. Only `Null`, non-numeric, negative and off-grid readings are dropped.
* **Missing readings:** never imputed. The main sample needs ≥ 90 % of 2013's half-hours: 1,038 of 1,117 ToU and 4,071 of 4,411 Std households.
* **Clock mismatch:** consumption timestamps are UTC and mark the end of the half-hour; tariff timestamps are London local time and mark the start. Each reading is shifted to its interval start and converted to local time before joining, so summer events are not one hour off. The alignment check at event edges failed one of 8 cells in its first, pre-set version; a control-adjusted version, adopted after that failure, passes all 8 (both in `01_eda`).
* **Daylight-saving days** (31 Mar, 27 Oct): entirely Normal-price, mapped by local time, never used as control days.
* **Bills:** A, B and C use exactly the same half-hours per household, scaled to a full year.

**Main design choices** (the notebooks label them D1–D32):
* **Event:** a run of consecutive High (or Low) half-hours. Window: event ± 6 h.
* **Control days:** up to 4 nearest days of the same day type with no event-window overlap in the matched hours (search ±28 days).
* **Day type:** weekday, or weekend/bank holiday.
* **RQ1 model:** household × half-hour-of-day × day-type fixed effects plus time fixed effects, clustered by household and date.
* **Usual use (RQ2):** one ridge regression per household, with 116 inputs (half-hour × day type, month, the Std-group mean at that half-hour and its interaction with time of day). The penalty is chosen by whole-week cross-validation.

---

## Limitations

The full running list is in [docs/limitations.md](docs/limitations.md). The three most important:

* **Associations, not causation.** Households opted in, and the RQ1 placebo failed (by a narrow margin, at Low-event times). Results describe opted-in London households in 2013. They may not transfer to a mandatory tariff or to today's prices.
* **Per-household estimates are noisy.** Under pure model error (Std households), the average absolute behavioural component is £6.28 a year, about 60 % of the ToU average absolute value (£10.35). Only group summaries and distributions should be read. No individual household's figure is meaningful on its own.
* **The data contain no income or demographic information,** so the study cannot say how gains and losses differ by income or class.

---

## Licence

* **Code:** [MIT License](LICENSE), © 2026 Urvashi Jha.
* **Data:** CC BY 4.0, UK Power Networks (see above).

Built with Claude Code; the author is re-checking all of the code.

---

## References

* UK Power Networks. (2014). *SmartMeter energy consumption data in London households* [Data set]. London Datastore. CC BY 4.0. https://data.london.gov.uk/dataset/smartmeter-energy-consumption-data-in-london-households-vqm0d
* Bañales, S., Dormido, R., & Duro, N. (2026). Explainable AI for predicting household demand flexibility: Insights from smart meter data and price-based programs. *Energy and AI, 24*, 100686. https://doi.org/10.1016/j.egyai.2026.100686
* Cambridge Economic Policy Associates. (2017). *Distributional impact of time of use tariffs* (Report for Ofgem). https://www.ofgem.gov.uk/system/files/docs/2017/07/distributional_impact_of_time_of_use_tariffs_1.pdf
* Cengiz, D., Dube, A., Lindner, A., & Zipperer, B. (2019). The effect of minimum wages on low-wage jobs. *Quarterly Journal of Economics, 134*(3), 1405–1454. https://doi.org/10.1093/qje/qjz014
* O'Neill, E., & Weeks, M. (2019). *Causal tree estimation of heterogeneous household response to time-of-use electricity pricing schemes* (EPRG Working Paper 1906). University of Cambridge. https://www.eprg.group.cam.ac.uk/eprg-working-paper-1906/
* Schmidheiny, K., & Siegloch, S. (2023). On event studies and distributed-lags in two-way fixed effects models: Identification, equivalence, and generalization. *Journal of Applied Econometrics, 38*(5), 695–713. https://doi.org/10.1002/jae.2971
* Schofield, J., Carmichael, R., Tindemans, S., Woolf, M., Bilton, M., & Strbac, G. (2014). *Residential consumer responsiveness to time-varying pricing* (Report A3, Low Carbon London LCNF project). Imperial College London. https://spiral.imperial.ac.uk/entities/publication/4322e7bf-0c73-43db-9b0d-28abe9442898
* Schofield, J., Carmichael, R., Tindemans, S., Woolf, M., Bilton, M., & Strbac, G. (2015). Experimental validation of residential consumer responsiveness to dynamic time-of-use pricing. *23rd International Conference on Electricity Distribution (CIRED)*. https://spiral.imperial.ac.uk/entities/publication/64d08916-d243-4f77-9add-5e2b3cc281b2
* Schofield, J. R. (2015). *Dynamic time-of-use electricity pricing for residential demand response: Design and analysis of the Low Carbon London smart-metering trial* [Doctoral thesis, Imperial College London]. https://spiral.imperial.ac.uk/entities/publication/4ad3c39f-8bf7-4a66-b832-5a189111e0fa
* Schofield, J. R., Tindemans, S. H., & Strbac, G. (2016). *A baseline-free method to identify responsive customers on dynamic time-of-use tariffs* [Preprint]. arXiv:1605.08078. https://arxiv.org/abs/1605.08078
