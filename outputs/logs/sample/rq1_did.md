# Stage log: rq1_did

- Run: 2026-12-07T21:56:49 (SAMPLE (demonstration only, not the study's findings))
- Produced by `report.ipynb` §6.2 (formerly `notebooks/02_rq1_did.ipynb`); runtime 6 s; peak memory of the report kernel so far 0.7 GB
- Model: kwh ~ tou_high + tou_low | household x half-hour-of-day x day-type + UTC half-hour; SEs two-way clustered (household, local date); pyfixest 0.70.0
- Placebo verdict: **PASS**; real coefficients reported as **effects**

## Placebo events: demand match (Std group, kWh per household-half-hour)

| type   |   placebo_events |   mean_demand_real_day |   mean_demand_placebo_day |   mean_abs_gap |   with_no_control_day |
|:-------|-----------------:|-----------------------:|--------------------------:|---------------:|----------------------:|
| High   |               63 |                0.22889 |                   0.22723 |      0.0040672 |                    23 |
| Low    |               85 |                0.22908 |                   0.22683 |      0.0093204 |                    38 |

## Placebo sample

| sample   |   rows |   households |   ToU households |   half-hours |   dates |   High half-hours |   Low half-hours |
|:---------|-------:|-------------:|-----------------:|-------------:|--------:|------------------:|-----------------:|
| placebo  | 462217 |           50 |               25 |         9246 |     290 |               704 |             1492 |

## Placebo coefficients (kWh per half-hour, two-way clustered by household and date)

| type   |        beta |        se |    ci_low |   ci_high |       p | ci_includes_0   |
|:-------|------------:|----------:|----------:|----------:|--------:|:----------------|
| High   | -0.00083322 | 0.0071841 | -0.01527  |  0.013604 | 0.90814 | True            |
| Low    |  0.0011962  | 0.0073671 | -0.013609 |  0.016001 | 0.87168 | True            |
- **Placebo verdict (pre-set rule: both 95% CIs include 0): PASS**

## Real-event sample

| sample      |   rows |   households |   ToU households |   half-hours |   dates |   High half-hours |   Low half-hours |
|:------------|-------:|-------------:|-----------------:|-------------:|--------:|------------------:|-----------------:|
| real events | 705152 |           50 |               25 |        14106 |     350 |               788 |             1660 |

## RQ1 coefficients (effects; kWh per half-hour and % of usual use; two-way clustered)

| type   |      beta |        se |      ci_low |   ci_high |        p |   tou_mean_kwh |   beta_pct |   ci_low_pct |   ci_high_pct |   benchmark_pct_banales |
|:-------|----------:|----------:|------------:|----------:|---------:|---------------:|-----------:|-------------:|--------------:|------------------------:|
| High   | -0.022947 | 0.0078134 | -0.038648   | -0.007245 | 0.00504  |        0.20343 |    -10.136 |    -15.965   |       -3.4389 |                    -4.6 |
| Low    |  0.019215 | 0.009808  | -0.00049456 |  0.038925 | 0.055798 |        0.20054 |     10.597 |     -0.24601 |       24.086  |                     5.7 |

## Placebo designs compared (sensitivity 6.1)

| design                | type   |   real_events |   fake_events |   real_half_hours |   fake_half_hours |   no_control_day |   mean_controls |   median_abs_days_from_real |   mean_demand_gap |
|:----------------------|:-------|--------------:|--------------:|------------------:|------------------:|-----------------:|----------------:|----------------------------:|------------------:|
| primary (D16)         | High   |            69 |            63 |               788 |               704 |               23 |          2.1111 |                          66 |         0.0040672 |
| primary (D16)         | Low    |            92 |            85 |              1660 |              1492 |               38 |          1.6706 |                          54 |         0.0093204 |
| ≥ 1 control day (D17) | High   |            69 |            51 |               788 |               572 |                0 |          3.4902 |                          63 |         0.0064177 |
| ≥ 1 control day (D17) | Low    |            92 |            51 |              1660 |               868 |                0 |          3.3333 |                          61 |         0.008168  |

## Sensitivity 6.1 sample

| sample                    |   rows |   households |   ToU households |   half-hours |   dates |   High half-hours |   Low half-hours |
|:--------------------------|-------:|-------------:|-----------------:|-------------:|--------:|------------------:|-----------------:|
| placebo, >= 1 control day | 476791 |           50 |               25 |         9538 |     288 |               572 |              868 |

## Sensitivity 6.1: placebo with >= 1 control day per fake event (kWh per half-hour)

| type   |       beta |        se |    ci_low |   ci_high |       p | ci_includes_0   |
|:-------|-----------:|----------:|----------:|----------:|--------:|:----------------|
| High   |  0.003316  | 0.0040342 | -0.004791 | 0.011423  | 0.41507 | True            |
| Low    | -0.0033085 | 0.0034458 | -0.010233 | 0.0036161 | 0.34169 | True            |
- Sensitivity 6.1 under the same rule: PASS (does not replace the pre-registered verdict, PASS)

## Sensitivity 6.2 sample

| sample                                |   rows |   households |   ToU households |   half-hours |   dates |   High half-hours |   Low half-hours |
|:--------------------------------------|-------:|-------------:|-----------------:|-------------:|--------:|------------------:|-----------------:|
| real events, no pre/post Normal hours | 575569 |           50 |               25 |        11514 |     343 |               788 |             1660 |

## Sensitivity 6.2: real events without pre/post Normal hours (effects)

| type   |      beta |        se |      ci_low |    ci_high |         p |   tou_mean_kwh |   beta_pct |   ci_low_pct |   ci_high_pct |   benchmark_pct_banales |
|:-------|----------:|----------:|------------:|-----------:|----------:|---------------:|-----------:|-------------:|--------------:|------------------------:|
| High   | -0.022593 | 0.007725  | -0.038117   | -0.0070686 | 0.0052111 |        0.20343 |    -9.9956 |    -15.78    |        -3.358 |                    -4.6 |
| Low    |  0.019397 | 0.0098508 | -0.00039908 |  0.039193  | 0.054615  |        0.20054 |    10.708  |     -0.19861 |        24.291 |                     5.7 |
