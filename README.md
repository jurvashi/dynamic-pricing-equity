# Who Gains from Dynamic Pricing?

Household responses to price events and their bill consequences in the Low Carbon London smart-meter trial, 2013.
**Author:** Urvashi Jha · December 2026

## Abstract

Dynamic electricity tariffs reward households that can move their use and may cost those that cannot. Using half-hourly smart-meter data from the Low Carbon London trial (2013; 1,038 dynamic-tariff and 4,071 flat-tariff households), I ask how dynamic-tariff households changed their use during price events, and what that meant for their bills. A difference-in-differences model, comparing each household with its own routine and with flat-tariff households, finds use 6.5 % lower during High-price and 5.8 % higher during Low-price half-hours. A placebo test with a pass rule fixed in advance failed narrowly, so these are associations, not causal effects. There is no evidence that the High-price reduction reappeared in the six hours around events. Using a per-household model of usual use to split each bill change, 84 % of dynamic-tariff households paid less than on the flat tariff, on average £13.14 a year: £6.10 from the price schedule itself and £7.03 from the behavioural component. Households whose usual use falls heavily in the evening peak gained least; on average, the schedule alone raised their bill. The main estimates keep their sign and significance under 80 % and 95 % coverage rules and a ±3 h event window.

**Main report:** [report.ipynb](report.ipynb) ([PDF](pdf/report.pdf)). It contains the full write-up (introduction, background, research questions, data and licence, methods with every change from the [study plan](docs/study_plan.md), findings, discussion, conclusion and references) and loads every table and figure from `outputs/`.

> **All results are associations, not causal effects.** Households chose to join the dynamic tariff, and the RQ1 placebo test, whose pass rule was fixed in advance, failed (fake Low-price events showed a small but significant ToU–Std difference). Read every number below as "ToU households used / paid … at these times", not "the tariff caused …".

---

## Headline results

**Sample:** 2013, households with at least 90 % of the year's half-hours recorded. That is 1,038 ToU households and 4,071 flat-tariff ("Std") households, 72–89 M half-hourly readings depending on the analysis.

### RQ1: response to price events ([notebook 02](notebooks/02_rq1_did.ipynb), [notebook 03](notebooks/03_rq1_eventstudy.ipynb))

| | Change in ToU use vs usual (95 % CI) | Earlier estimate (Bañales et al., 2026) |
|---|---|---|
| High-price half-hours (67.20 p/kWh) | **−6.5 %** (−7.7 to −5.3) | −4.6 % |
| Low-price half-hours (3.99 p/kWh) | **+5.8 %** (+4.1 to +7.7) | +5.7 % |

These come from a difference-in-differences model. It compares ToU with Std households, relative to each household's routine at the same half-hour and day type. Standard errors are clustered by household and by date.

* **H1a and H1b: in line with expectations**, but as associations. The placebo failed: fake Low events gave −0.00203 kWh per half-hour, 95 % CI −0.00406 to −0.000002, p = 0.0498. Fake High events gave no difference.
* **H1c (High-event use moved into the surrounding hours): not supported.** Summed over the 6 h before and after a High event, ToU use changes by −0.042 kWh per household per event (95 % CI −0.084 to +0.000). An event study restricted to "clean" events (no other event within 6 h) gives +0.010 (CI −0.015 to +0.035). Neither gives evidence that the saved use reappears; the clean-event CI still allows up to about a fifth of the during-event reduction (−0.164 kWh) to be shifted.
* **Lower use before Low events: a finding with two readings.** In the 6 h before a Low event, ToU use is 0.050 kWh per household per event below routine (95 % CI −0.071 to −0.029; all 12 half-hour bins below 0). Among clean events it is 0.030 kWh (CI −0.047 to −0.013). Two readings fit this, and the design cannot separate them:
  1. *Anticipation / delayed use:* households hold back flexible use until the cheap period starts.
  2. *A pre-trend:* ToU and Std households differ at those times for reasons unrelated to the coming price. If so, the same difference may also be present during Low half-hours and bias the Low estimate.

  This links to the failed placebo. On fake Low events, with no price signal, ToU use was 0.0020 kWh per half-hour below Std. That is about the size of the pre-Low gap among clean events (0.0025 per half-hour; 0.0042 with all events), so reading 2 cannot be ruled out. The placebo tested the fake event half-hours, not the hours before them, so it does not decide between the readings either. We do not claim which one is right.

### RQ2: who gains, and why ([notebook 04](notebooks/04_baseline_model.ipynb), [notebook 05](notebooks/05_rq2_bills.ipynb))

Three bills per ToU household, over exactly the same half-hours:
* **A** = usual use at the flat price (14.228 p/kWh);
* **B** = usual use at dynamic prices;
* **C** = actual use at dynamic prices.

"Usual use" is predicted by a per-household ridge regression trained on Normal-price half-hours away from any event. It is used only inside the ±6 h windows around price events; everywhere else usual use equals actual use.

| £ per ToU household per year | Mean (95 % household-bootstrap CI) |
|---|---|
| Bill A (flat tariff, usual use) | £488.51 |
| **B − A: price-schedule effect** | **−£6.10** (−6.91 to −5.32) |
| **C − B: behavioural component** | **−£7.03** (−7.95 to −6.13) |
| **C − A: total change** | **−£13.14** (−14.37 to −11.97) |

* **H2a: partly supported.** 84 % of ToU households pay less (86 % by a model-free check). But the price schedule accounts for only 46 % of the average saving (CI 42–51 %), not "most" of it.
* **H2b: not supported as stated.** Measured against the saving, the behavioural component is not small: it is about half of it (though only about 1.4 % of bill A). 71 % of households have a behavioural saving. That saving is no more concentrated than model noise alone would produce: the top 20 % of households hold 67 % of it, against 78 % when the same calculation is run on Std households. The 29 % whose behavioural component raised their bill cannot be told apart from noise (49 % of Std households show the same).
* **H2c: inconclusive.** 16 % of ToU households pay more. Of these, 69 % have a usual routine that suits the dynamic prices poorly (B − A > 0), and 28 % show a behavioural saving, so the literal H2c pattern fits about 5 % of ToU households. Per-household behavioural components are dominated by noise (51 % of Std households show a "saving" under noise alone), so H2c cannot be tested household by household.
* **Agreement with RQ1.** The usual-use model implies −6.2 % in High and +6.7 % in Low half-hours. Both lie inside the RQ1 CIs.
* **Is the behavioural component model bias?** A placebo-window check applies the same model to fake event windows where no price signal was sent. It gives +£0.13 (CI −0.59 to +0.82), 2 % of the real value (PASS): no evidence of a model bias larger than about £0.8 a year at event-like times. This check was added after the results were seen, with its pass rule written down first ([notebook 05b](notebooks/05b_rq2_placebo_windows.ipynb)).

### The three figures ([notebook 07](notebooks/07_figures.ipynb))

| | |
|---|---|
| ![Event study](outputs/figures/fig1_event_study.png) | **Figure 1.** ToU use before, during and after High and Low events. |
| ![Bill distributions](outputs/figures/fig2_bill_distributions.png) | **Figure 2.** Spread of B − A, C − B and C − A across ToU households. Std households show the spread due to model noise. |
| ![Routine vs response](outputs/figures/fig3_components_scatter.png) | **Figure 3.** Each ToU household's behavioural component against its price-schedule effect, with quadrant shares. |

### Robustness ([notebook 06](notebooks/06_robustness.ipynb))

The study plan (§5.6) lists five robustness checks. This project runs two of them:
* **coverage thresholds of 80 % and 95 %**, instead of 90 %;
* **a ±3 h event window**, instead of ±6 h.

Each variant changes one choice and re-runs the RQ1 difference-in-differences and the RQ2 bill decomposition, with everything else fixed. The rule, set before running, is that a result **holds** if it keeps its sign and its 95 % CI excludes 0.

**The headline estimates keep their sign and significance under all three variants.** That means all 15 informative checks: β_H, β_L, and mean B − A, C − B and C − A in each variant. The other 12 cells of the 27 either repeat β in % or are shares that could hardly have a CI that includes 0. The coverage variants change only 0.8–1.5 % of households, so they are weak tests.

| | main | 80 % coverage | 95 % coverage | ±3 h window |
|---|---|---|---|---|
| High-price change in use | −6.5 % | −6.5 % | −6.5 % | −6.3 % |
| Low-price change in use | +5.8 % | +5.8 % | +5.9 % | +6.1 % |
| B − A / C − B / C − A, £/yr | −6.10 / −7.03 / −13.14 | −6.09 / −7.09 / −13.18 | −6.07 / −7.07 / −13.13 | −6.09 / −6.81 / −12.90 |
| share paying less | 84 % | 84 % | 84 % | 84 % |

With ±3 h windows, the behavioural component is 97 % of its ±6 h value. That variant also changes the usual-use model's training hours and the control days, so this shows the result survives a narrower window, not exactly where the behaviour sits.

The other checks are **future work**:
* leaving out one event at a time;
* using log kWh as the outcome.

Fake event dates (the placebo test) were run as part of RQ1 (failed) and RQ2 (passed), as reported above. The robustness checks do not change the "associations" reading: they vary the sample and the window, not the fact that households chose the tariff.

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

Every decision is logged with counts in `outputs/logs/clean.md` and `outputs/logs/events.md`.

| Issue in the raw files | Decision |
|---|---|
| 5,560 readings are the text `Null`, each at an off-grid timestamp (e.g. 12:32:41) | Dropped and logged. These are the only off-grid timestamps. |
| 115,453 exact duplicate (household, timestamp) rows, always with the same kWh | One copy kept, the rest logged. A duplicate key with conflicting values would be dropped entirely; none occur. |
| Zero readings (2.0 M overall) and high values (maximum 10.76 kWh per half-hour) | **Kept**, including mostly-zero households, and counted in the log. Only `Null`, non-numeric, negative and off-grid readings are dropped. |
| Missing readings | **Never imputed.** A household enters the main sample if at least 90 % of 2013's 17,520 half-hours are present. That keeps 1,038 of 1,117 ToU and 4,071 of 4,411 Std households with 2013 data. |
| **Clock mismatch** between consumption and tariff files | Consumption timestamps are UTC and mark the *end* of the half-hour. Tariff timestamps are London local time and mark the *start*. A naive join would put every summer event one hour off. Each reading is mapped to the interval [ts − 30 min, ts), converted to local time, and then joined. The alignment is checked at every event edge: a first, pre-set version failed one of 8 type × season × edge cells (High, summer, end; the same drop appears on control days); a control-adjusted version, adopted after that failure, passes in all 8. Both are reported in `01_eda`. |
| Daylight-saving days (31 Mar, 27 Oct 2013) | Both are entirely Normal-price. Readings are mapped by local wall-clock time, never used as control days, and tested in pytest. |
| Bills | A, B and C are computed over exactly the same half-hours for each household (asserted), then scaled to a full year. |

**Main design choices** (the notebooks label them D1–D32):
* **Event:** a run of consecutive High (or Low) half-hours. Window: event ± 6 h.
* **Control days:** up to 4 nearest days of the same day type with no event-window overlap in the matched hours (search ±28 days).
* **Day type:** weekday, or weekend/bank holiday.
* **RQ1 model:** household × half-hour-of-day × day-type fixed effects plus time fixed effects, clustered by household and date.
* **Usual use (RQ2):** one ridge regression per household, with 116 inputs (half-hour × day type, month, the Std-group mean at that half-hour and its interaction with time of day). The penalty is chosen by whole-week cross-validation.

---

## Limitations

The full running list is in [docs/limitations.md](docs/limitations.md). The most important points:

* **Associations, not causation.** Households opted in, and the RQ1 placebo failed (by a narrow margin, at Low-event times). Results describe opted-in London households in 2013. They may not transfer to a mandatory tariff or to today's prices.
* **The behavioural component only covers ±6 h around events.** Use moved further away (e.g. to the next day), and any effect of simply being on the tariff, are not captured.
* **Per-household estimates are noisy.** Under pure model error (Std households), the average absolute behavioural component is £6.28 a year, about 60 % of the ToU average absolute value (£10.35). Only group summaries and distributions should be read. No individual household's figure is meaningful on its own.
* **The confidence intervals reflect household sampling only,** not the uncertainty of each household's usual-use model.
* **The pre-set flat-tariff check (D27) could not fail by design.** The usual-use model uses the Std-group mean as an input. The informative placebo-window check (D29) was added after the results were seen.
* **Lower use before Low events is unexplained.** It may be use delayed into the cheap period (anticipation) or a pre-trend, a ToU–Std difference unrelated to price, The fake-Low placebo gap keeps the second reading open, but smaller fake-Low gaps that are not significant appear in the D17 placebo and the D29 check. The design cannot tell them apart.
* **The two event-study designs disagree** on use after High events and on the size of the Low response, probably because many High events are followed directly by Low events.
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
