# Limitations and future work (running list for the README)

## RQ1 difference-in-differences (`notebooks/02_rq1_did.ipynb`)
- The placebo (D16), with its pass rule fixed before the results, failed: the fake-Low 95 % CI is −0.00406 to −0.000002 kWh (p = 0.0498).
  β_H and β_L are therefore reported as associations, not causal effects.
- Households opted in to the dynamic tariff, so the results describe opted-in households (London, 2013).
- β is not net energy saved: use shifted to other hours is not netted out (see the event study).
- Sensitivity 6.1 (D17, chosen after the result) passes the same rule. But it changes control days and the set of
  events tested at the same time (106 of 161 events have a twin; few winter Low events), so it cannot separate the
  two. **Future work:** run the primary placebo on only the 106 real events that have a D17 twin. Not run, because it
  would be another analysis chosen after the result (decided 2026-12-03).
- Sensitivity 6.2 (D18) rules out only one reason for the gap to Bañales et al. on High: including the pre/post-event
  hours. Differences in method, the coverage rule and the control-day rules are untested.

## RQ1 event study (`notebooks/03_rq1_eventstudy.ipynb`)
- H1c is not supported. Shifting further than 6 h from an event (e.g. to the next day) is outside the design.
- The main (distributed-lag) model and the clean-event stacked design disagree after High events (−0.050 vs
  +0.009 kWh over 6 h) and on the size of the Low response (0.0118 vs 0.0207 kWh per half-hour). A possible
  reason: 26 of 69 High events are followed immediately by a Low event, so their after-High half-hours are
  during-Low half-hours (306 of 828). The main model separates the two only by assuming the effects add up.
- 290 of the 1,100 before-Low half-hours are themselves High-price half-hours. The lower use before Low events
  also appears among clean events, which have no such overlap.
- The pooled "2 h or later" bin averages over events of very different lengths (High 6–48, Low 4–60 half-hours).
- Lower use before Low events (−0.050 kWh over 6 h, CI −0.071 to −0.029; clean events −0.030, CI −0.047 to −0.013)
  is reported as a finding with two readings, and we do not claim which is right:
  - anticipation / delayed use: households hold back flexible use until the cheap period;
  - a pre-trend: a ToU–Std difference at those times unrelated to price. If it carries into Low half-hours, β_L and
    the during-Low bins are biased by an unknown amount.
  The failed placebo is the link: fake Low events showed a gap of −0.0020 kWh per half-hour with no price signal,
  about the size of the clean-design pre-Low gap (−0.0025 per half-hour; −0.0042 in the main design). The placebo
  measured fake event half-hours, not the hours before them, so it cannot settle it. The model-based D29 check did not
  detect a fake-Low gap (−0.00030 kWh, CI −0.00123 to +0.00063); its CI overlaps the placebo's.
  **Future work:** estimate before-event bins around the fake Low events (a placebo event study). Not run: it would be
  chosen after the result.
- The full run needs the Mac awake and on power: it took 10 h of wall-clock time because the machine slept
  overnight (projected about 20 min awake).

## RQ2 usual consumption and bills (`notebooks/04_baseline_model.ipynb`, `05_rq2_bills.ipynb`)
- The behavioural component covers only the event ±6 h windows (D23). Use moved further away, and any effect of
  simply being on the tariff, are not captured.
- Household-bootstrap CIs reflect which households were sampled, not the uncertainty of each household's model.
- Per-household behavioural components are noisy: under pure model error (Std households) the mean |C − B| is
  £6.28/yr, about the size of the ToU average (−£7.03). Shares, concentration and "who responded" cannot be read
  per household. The Std noise benchmark was added after seeing the results (descriptive only).
- The ridge penalty chosen (α = 0.01) is the smallest value on the pre-set grid; held-out error barely changes
  between 0.01 and 0.1.
- 1.0 % of event-window predictions are negative (kept, not clipped).
- The flat-tariff false-response check (D27) passes, but it cannot fail by design. Each model uses the Std-group mean
  as an input (α = 0.01), so the Std average prediction reproduces the Std mean at every half-hour. It cannot
  detect ToU-specific bias at event times (found in review, after the results). The RQ1 placebo failed, so all
  RQ2 results are associations.
- **Placebo-window check (D29, added after results; notebook 05b): PASS.** ToU models refitted without the fake
  windows give a mean behavioural component of +£0.13 per household per year on the RQ1 fake windows
  (95 % CI −0.59 to +0.82), 2 % of the real −£7.03. On the real windows the refitted models give −£7.05
  (vs −£7.03), so the refit is a fair stand-in. Limits:
  - 11 of 161 real events (late-year GMT, mostly long Low) have no fake twin, and twin dates are a median of
    42 days (up to 355) from the real event; days are matched on clock hours, season, day type and Std demand only;
  - the refit trains on about 6,700 half-hours per ToU household instead of about 12,500, with only about a
    quarter of the usual training data in January and February;
  - noisier models widen the bootstrap CI, which makes part (a) of the rule easier to pass (part (b) is unaffected);
  - the Std refit is near zero by construction (as for D27) and is descriptive only;
  - model-estimation error is still not in the CIs.
- The H2a/H2c shares (84 % pay less, 16 % pay more) are per-household and contain model error. A model-free version
  (actual use at dynamic vs flat prices) gives 86 % / 14 %.

## Robustness (`notebooks/06_robustness.ipynb`, D30–D32)
- All headline results hold under 80 % and 95 % coverage and a ±3 h window (27 of 27 cells under the pre-set rule).
  Only 15 of these cells are informative (β_H, β_L, mean B − A, C − B, C − A per variant). The β-in-% cells repeat
  the kWh test, and the two shares are far from 0.
- The coverage variants change only 0.8–1.5 % of households (about 99 % sample overlap with the main analysis), so
  they are weak tests.
- The ±3 h variant also re-selects control days (13 vs 27 events with fewer than 4 controls; mean distance 6.9 vs
  8.5 days). Its 97 % ratio therefore mixes a narrower window, a new training set and new controls.
- The bootstrap CIs leave out each household's model-estimation error, here as elsewhere.
- Only one choice is changed at a time, and interactions are not tested. The ridge penalty is not re-tuned per variant
  (α = 0.01 from notebook 04). No placebo is run per variant.
- The ±3 h variant measures a narrower behavioural component by construction (−£6.81 vs −£7.03), and its usual-use model
  trains on the hours 3–6 h from events.
- Not run (future work): leave-one-event-out; log-kWh outcomes. The event study was not re-run under the variants.
