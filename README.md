# Who Gains from Dynamic Pricing?

Household responses to price events and their bill consequences in the Low Carbon London smart-meter trial, 2013.
**Author:** Urvashi Jha · December 2026

## Abstract

Dynamic electricity tariffs reward households that can move their use and may cost those that cannot. Using half-hourly smart-meter data from the Low Carbon London trial (2013; 1,038 dynamic-tariff and 4,071 flat-tariff households), I ask how dynamic-tariff households changed their use during price events, and what that meant for their bills. A difference-in-differences model, comparing each household with its own routine and with flat-tariff households, finds use 6.5 % lower during High-price and 5.8 % higher during Low-price half-hours. A placebo test with a pass rule fixed in advance failed narrowly, so these are associations, not causal effects. There is no evidence that the High-price reduction reappeared in the six hours around events. I then use a per-household model of usual use to split each bill change. An estimated 84 % of dynamic-tariff households paid less than they would have under the flat tariff. Across all dynamic-tariff households, the average estimated annual bill reduction was £13.14, comprising approximately £6.10 from the price schedule and £7.03 from the estimated behavioural component. Households whose usual use falls heavily in the evening peak gained least; on average, the schedule alone raised their bill. The main estimates keep their sign and significance under 80 % and 95 % coverage rules and a ±3 h event window.

![Graphical abstract: (1) the data and the 2013 prices; (2) ToU households used 6.5 % less in High-price and 5.8 % more in Low-price half-hours; (3) across all ToU households, the mean estimated bill reduction was £13.14 a year, £6.10 from the price schedule and £7.03 from the estimated behavioural component; (4) households with the most evening use gained least, and for them the schedule alone raised the bill.](outputs/figures/graphical_abstract.png)

*Graphical abstract. Every number is read from `outputs/tables/` by [graphical_abstract.py](graphical_abstract.py) (`make abstract`).*

**Main report:** [report.ipynb](report.ipynb) ([PDF](pdf/report.pdf))

**How the report is organised.** §1–5 give the motivation, background, research questions, data and methods. §6 holds
the findings and all the analysis code:
* §6.1 difference-in-differences and placebo test;
* §6.2 event study (Figure 1);
* §6.3 usual-use model, bills and who gains (Figures 2–4);
* §6.4 robustness;
* §6.5 summary of hypotheses.

Each part of §6 follows the same steps (data → model → validation → estimate → sensitivity) and ends with a
**Findings** summary. §7–9 hold the discussion, conclusion and references. The appendices hold:
* **A:** tests of every analysis function on hand-made examples;
* **B:** supporting analyses (sensitivity checks, the flat-tariff check, the model-noise benchmark);
* **C:** technical notes.

Appendix code is collapsed in the notebook and left out of the PDF.

> **All results are associations, not causal effects.** Households chose to join the dynamic tariff, and the RQ1 placebo test, whose pass rule was fixed in advance, failed (fake Low-price events showed a small but significant ToU–Std difference).

---

## Headline results

**Sample:** 2013, households with at least 90 % of the year's half-hours recorded. That is 1,038 ToU households and 4,071 flat-tariff ("Std") households, 72–89 M half-hourly readings depending on the analysis.

### RQ1: do ToU households respond to price events? (report §6.1–6.2)

| Hypothesis | Result |
|---|---|
| **H1a.** Less use during High-price half-hours | **Supported (association):** −6.5 % (95 % CI −7.7 to −5.3); Bañales et al. found −4.6 % |
| **H1b.** More use during Low-price half-hours | **Supported (association):** +5.8 % (+4.1 to +7.7); Bañales et al. found +5.7 % |
| **H1c.** High-price use moves to the hours just before and after | **Not supported:** −0.042 kWh per household per event over the ±6 h (CI −0.084 to +0.000); clean events +0.010 (−0.015 to +0.035) |

The placebo test failed narrowly (fake Low events: −0.00203 kWh per half-hour, p = 0.0498), so these are associations. ToU use is also lower in the 6 h before Low events (−0.050 kWh, CI −0.071 to −0.029). This could be anticipation (holding use back for the cheap period) or a pre-trend; the design cannot tell which.

### RQ2: who gains on the dynamic tariff? (report §6.3)

Each ToU household's bill change is split into a **price-schedule effect** (usual use at dynamic vs flat prices, B − A) and an **estimated behavioural component** (actual vs usual use at dynamic prices, C − B).

The behavioural component represents the difference between observed consumption and model-predicted usual consumption, both priced at the dynamic rates. It should be interpreted as an accounting decomposition rather than a separately identified causal effect.

| Hypothesis | Result (£ per household per year, 95 % CI) |
|---|---|
| **H2a.** Most pay less, mostly because of the price schedule | **Partly supported:** an estimated 84 % pay less. The mean change across all ToU households is −£13.14 (−14.37 to −11.97), but the schedule (−£6.10) is only 46 % of it. |
| **H2b.** Behavioural savings are small and concentrated in a few households | **Not supported:** the estimated component averages −£7.03 (−7.95 to −6.13) across all ToU households, about half the saving, and is no more concentrated than model noise. |
| **H2c.** Some households lose despite responding, because their routine falls in High-price times | **Inconclusive:** 16 % pay more, but per-household behavioural components are too noisy to test this. |

The two parts are rounded separately, so they add up to £13.13, not £13.14 (unrounded: 6.102 + 7.034 = 13.136).

A placebo-window check (added after results) found no sign that the average behavioural component is model bias: +£0.13 (CI −0.59 to +0.82).

**Robustness** (report §6.4): all headline estimates keep their sign and significance with 80 % or 95 % coverage and with a ±3 h event window.

---

## How to reproduce

There are two ways to run the code.

| | Full data (the study's results) | Bundled sample (demonstration only) |
|---|---|---|
| Input | 168 raw CSV files + `Tariffs.xlsx`, downloaded to `data/raw/` (about 8 GB) | `data/sample/` in this repo: 50 households (25 ToU, 25 Std), 2013, 3.8 MB |
| Command | `make all` | `make sample` |
| Runtime | about 1.5 h with the machine awake | about 10 min |
| Memory | about 12 GB RAM at peak; a 16 GB machine is enough | about 1 GB |
| Outputs | `outputs/{tables,figures,logs}/`, notebooks executed in place | the same folders with a `sample/` subfolder, and executed notebooks in `outputs/notebooks/sample/` (not committed); nothing full-data is overwritten |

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
   | `report` | [report.ipynb](report.ipynb): the written study **and all analysis code**: DiD and placebo (§6.1), event study (§6.2), usual-use model, bills and placebo-window check (§6.3), robustness (§6.4), all figures, Appendices A–B | about 45 min (+ about 20 min to re-fit the event study) | about 12 GB |

   `make all` re-fits the event study inside the report (`RUN_EVENT_STUDY=1`, about 20 min more with the machine awake; the
   committed fit once took 10 h of wall-clock time because the machine slept). `make report` on its own loads the saved
   event-study fit and re-runs everything else.

   PDFs of the report and the two helper notebooks are in [pdf/](pdf/) (`make pdf`, which needs Google Chrome for
   the HTML-to-PDF step).
4. **Development run.** `DEV=1 make …` uses a fixed 200-household subset of the full data and writes to `*/dev/` folders.

Every tunable number (prices, thresholds, windows, seeds) is in [config.yaml](config.yaml). Derived data (`data/interim/`, `data/processed/`) are not committed.

### Layout

```
dynamic-pricing-equity/
├── README.md                  this file
├── report.ipynb               main report: the written study and all analysis code (§6), Appendices A–C
├── notebooks/                 helper notebooks, run before the report
│   ├── 00_preprocessing.ipynb   runs and documents src/: ingest, clean, events, placebo, ±3 h events
│   └── 01_eda.ipynb             exploratory analysis and the clock-alignment check
├── src/                       data-processing modules (used by 00_preprocessing)
│   ├── common.py                shared helpers: config, paths, run modes, DuckDB, stage logs
│   ├── ingest.py                raw CSVs + Tariffs.xlsx → Parquet
│   ├── clean.py                 cleaning, clock alignment, coverage, 2013 panel
│   ├── events.py                price events, event windows, control days
│   ├── placebo.py               fake events for the placebo tests
│   └── sample.py                builds the 50-household sample in data/sample/
├── tests/                     pytest for the src/ modules (small synthetic data)
├── data/
│   ├── sample/                50-household demonstration sample, 2013 (CC BY 4.0) + its README
│   ├── raw/                   full download goes here (not committed)
│   ├── interim/               intermediate Parquet files (generated, not committed)
│   └── processed/             analysis-ready Parquet files (generated, not committed)
├── outputs/
│   ├── tables/                results tables (CSV); sample/ = the sample run's tables
│   ├── figures/               figures, incl. graphical_abstract.png; sample/ = the sample run's figures
│   └── logs/                  one log per stage: rows in/out, drops and key numbers; sample/ likewise
├── pdf/                       PDFs of report.ipynb and the two helper notebooks (`make pdf`)
├── graphical_abstract.py      draws the graphical abstract from outputs/tables/ (`make abstract`)
├── config.yaml                every tunable number: prices, thresholds, windows, seeds
├── Makefile                   `make all` (full data), `make sample` (demonstration), `make pdf`
├── requirements.txt           Python packages (unpinned)
├── requirements-lock.txt      exact versions used
├── pytest.ini                 test settings
└── LICENSE                    MIT licence for the code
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

**Terms of use.** Use of the London Datastore is governed by its [terms and conditions](https://data.london.gov.uk/about/terms-and-conditions). As those terms ask: the Greater London Authority cannot warrant the quality or accuracy of the data reused here.

**Relevant resources:**
* Data provider: [UK Power Networks](https://www.ukpowernetworks.co.uk/); host: [London Datastore](https://data.london.gov.uk/about/) (Greater London Authority); trial: [Low Carbon London](https://innovation.ukpowernetworks.co.uk/projects/low-carbon-london/).
* Dataset page and downloads: [SmartMeter Energy Consumption Data in London Households](https://data.london.gov.uk/dataset/smartmeter-energy-consumption-data-in-london-households-vqm0d).
* Licence deed: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) ([legal code](https://creativecommons.org/licenses/by/4.0/legalcode)).
* Software documentation:
  * data handling: [DuckDB](https://duckdb.org/docs/), [pandas](https://pandas.pydata.org/docs/), [PyArrow](https://arrow.apache.org/docs/python/);
  * models: [pyfixest](https://py-econometrics.github.io/pyfixest/) (fixed-effects regressions), [scikit-learn](https://scikit-learn.org/stable/) and [LightGBM](https://lightgbm.readthedocs.io/) (model comparison);
  * figures and tests: [matplotlib](https://matplotlib.org/stable/), [pytest](https://docs.pytest.org/);
  * notebooks: [Jupyter nbconvert](https://nbconvert.readthedocs.io/).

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

The full list is in report §7.1. The three most important:

* **Associations, not causation.** Households opted in, and the RQ1 placebo failed (by a narrow margin, at Low-event times). Results describe opted-in London households in 2013. They may not transfer to a mandatory tariff or to today's prices.
* **Per-household estimates are noisy.** Under pure model error (Std households), the average absolute behavioural component is £6.28 a year, about 60 % of the ToU average absolute value (£10.35). Only group summaries and distributions should be read. No individual household's figure is meaningful on its own.
* **The data contain no income or demographic information,** so the study cannot say how gains and losses differ by income or class.

---

## Licence

* **Code:** [MIT License](LICENSE), © 2026 Urvashi Jha.
* **Data:** CC BY 4.0, UK Power Networks (see above).

**AI disclosure:** this project was built with Claude Code (Anthropic's AI coding assistant); how it was used is described at the start of the [report](report.ipynb).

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
