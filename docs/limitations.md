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
