# Limitations and future work (running list for the README)

## RQ1 difference-in-differences (`notebooks/02_rq1_did.ipynb`)
- The pre-registered placebo (D16) failed: the fake-Low 95 % CI is −0.00406 to −0.000002 kWh (p = 0.0498).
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
- Lower use before Low events cannot be told apart from a ToU–Std difference at those clock times (the placebo
  failed at Low-event times).
- The full run needs the Mac awake and on power: it took 10 h of wall-clock time because the machine slept
  overnight (projected about 20 min awake).
