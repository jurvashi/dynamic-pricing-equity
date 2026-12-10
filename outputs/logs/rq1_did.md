# Stage log: rq1_did

- Run: 2026-12-09T15:48:08 (full data)
- Produced by `report.ipynb` §6.1 (formerly `notebooks/02_rq1_did.ipynb`); runtime 1,029 s; peak memory of the report kernel so far 11.0 GB
- Model: kwh ~ tou_high + tou_low | household x half-hour-of-day x day-type + UTC half-hour; SEs two-way clustered (household, local date); pyfixest 0.70.0
- Placebo verdict: **FAIL**; real coefficients reported as **associations**

## Placebo events: demand match (Std group, kWh per household-half-hour)

| type   |   placebo_events |   mean_demand_real_day |   mean_demand_placebo_day |   mean_abs_gap |   with_no_control_day |
|:-------|-----------------:|-----------------------:|--------------------------:|---------------:|----------------------:|
| High   |               66 |                0.22453 |                   0.22359 |      0.0048477 |                    26 |
| Low    |               84 |                0.22249 |                   0.22097 |      0.0074148 |                    36 |

## Placebo sample

| sample   |     rows |   households |   ToU households |   half-hours |   dates |   High half-hours |   Low half-hours |
|:---------|---------:|-------------:|-----------------:|-------------:|--------:|------------------:|-----------------:|
| placebo  | 47091675 |         5109 |             1038 |         9228 |     294 |               740 |             1474 |

## Placebo coefficients (kWh per half-hour, two-way clustered by household and date)

| type   |        beta |        se |     ci_low |     ci_high |        p | ci_includes_0   |
|:-------|------------:|----------:|-----------:|------------:|---------:|:----------------|
| High   | -0.00055986 | 0.0010804 | -0.0026862 |  0.0015664  | 0.6047   | True            |
| Low    | -0.002032   | 0.0010315 | -0.0040622 | -1.8945e-06 | 0.049788 | False           |
- **Placebo verdict (pre-set rule: both 95% CIs include 0): FAIL**

## Real-event sample

| sample      |     rows |   households |   ToU households |   half-hours |   dates |   High half-hours |   Low half-hours |
|:------------|---------:|-------------:|-----------------:|-------------:|--------:|------------------:|-----------------:|
| real events | 71974286 |         5109 |             1038 |        14106 |     350 |               788 |             1660 |

## RQ1 coefficients (associations; kWh per half-hour and % of usual use; two-way clustered)

| type   |      beta |        se |     ci_low |   ci_high |          p |   tou_mean_kwh |   beta_pct |   ci_low_pct |   ci_high_pct |   benchmark_pct_banales |
|:-------|----------:|----------:|-----------:|----------:|-----------:|---------------:|-----------:|-------------:|--------------:|------------------------:|
| High   | -0.015549 | 0.0015964 | -0.018689  | -0.01241  | 0          |        0.22338 |    -6.5079 |      -7.7206 |       -5.263  |                    -4.6 |
| Low    |  0.011559 | 0.0017185 |  0.0081791 |  0.014939 | 7.1418e-11 |        0.20982 |     5.8301 |       4.0562 |        7.6655 |                     5.7 |

## Placebo designs compared (sensitivity A)

| design                | type   |   real_events |   fake_events |   real_half_hours |   fake_half_hours |   no_control_day |   mean_controls |   median_abs_days_from_real |   mean_demand_gap |
|:----------------------|:-------|--------------:|--------------:|------------------:|------------------:|-----------------:|----------------:|----------------------------:|------------------:|
| primary (D16)         | High   |            69 |            66 |               788 |               740 |               26 |          1.9091 |                        34   |         0.0048477 |
| primary (D16)         | Low    |            92 |            84 |              1660 |              1474 |               36 |          1.869  |                        62.5 |         0.0074148 |
| ≥ 1 control day (D17) | High   |            69 |            52 |               788 |               572 |                0 |          3.4423 |                        31.5 |         0.006546  |
| ≥ 1 control day (D17) | Low    |            92 |            54 |              1660 |               874 |                0 |          3.2778 |                        59.5 |         0.0068418 |

## Sensitivity A sample

| sample                    |     rows |   households |   ToU households |   half-hours |   dates |   High half-hours |   Low half-hours |
|:--------------------------|---------:|-------------:|-----------------:|-------------:|--------:|------------------:|-----------------:|
| placebo, >= 1 control day | 49289901 |         5109 |             1038 |         9658 |     296 |               572 |              874 |

## Sensitivity A: placebo with >= 1 control day per fake event (kWh per half-hour)

| type   |        beta |         se |     ci_low |    ci_high |       p | ci_includes_0   |
|:-------|------------:|-----------:|-----------:|-----------:|--------:|:----------------|
| High   |  0.00032001 | 0.00075705 | -0.0011699 | 0.0018099  | 0.67282 | True            |
| Low    | -0.00053244 | 0.00077621 | -0.00206   | 0.00099516 | 0.49328 | True            |
- Sensitivity A under the same rule: PASS (does not replace the verdict under the rule fixed in advance, FAIL)

## Sensitivity B sample

| sample                                |     rows |   households |   ToU households |   half-hours |   dates |   High half-hours |   Low half-hours |
|:--------------------------------------|---------:|-------------:|-----------------:|-------------:|--------:|------------------:|-----------------:|
| real events, no pre/post Normal hours | 58750921 |         5109 |             1038 |        11514 |     343 |               788 |             1660 |

## Sensitivity B: real events without pre/post Normal hours (associations)

| type   |      beta |        se |     ci_low |   ci_high |          p |   tou_mean_kwh |   beta_pct |   ci_low_pct |   ci_high_pct |   benchmark_pct_banales |
|:-------|----------:|----------:|-----------:|----------:|-----------:|---------------:|-----------:|-------------:|--------------:|------------------------:|
| High   | -0.015602 | 0.0016052 | -0.018759  | -0.012444 | 0          |        0.22338 |    -6.5284 |      -7.7472 |       -5.277  |                    -4.6 |
| Low    |  0.011414 | 0.0017395 |  0.0079929 |  0.014836 | 1.9682e-10 |        0.20982 |     5.7529 |       3.9602 |        7.6085 |                     5.7 |
