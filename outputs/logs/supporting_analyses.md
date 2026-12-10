# Stage log: supporting analyses (report Appendix B)

- Run: 2026-12-09T23:13:44 (full data)
- Produced by `report.ipynb` Appendix B; runtime 346 s; peak memory of the report kernel so far 12.0 GB
- Sensitivity A under the placebo rule: PASS (the verdict under the rule fixed in advance stays FAIL)
- Flat-tariff false-response check (D27, pre-set): **PASS**; uninformative by construction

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

## Flat-tariff false-response check (D27)

| quantity                     |   estimate |   ci_low |   ci_high | unit             |
|:-----------------------------|-----------:|---------:|----------:|:-----------------|
| Std mean C − B (behavioural) |  0.0073173 | -0.27541 |   0.30123 | £/household/year |
| Std mean |C − B|             |  6.2797    |  6.0531  |   6.509   | £/household/year |
| ToU mean C − B, for scale    | -7.0335    | -7.9546  |  -6.1266  | £/household/year |
- **False-response verdict (pre-set rule: 95% CI of Std mean C - B includes 0): PASS**. Caveat: the Std mean is one of the model's inputs, so the Std average is close to zero by construction; the check cannot detect ToU-specific bias at event times.

## Per-household behavioural component: ToU vs Std noise benchmark

| statistic                            |         ToU |   Std (model noise only) |
|:-------------------------------------|------------:|-------------------------:|
| households                           | 1,038       |              4,071       |
| sd of C − B (£/yr)                   |    15.135   |                  9.7129  |
| mean |C − B| (£/yr)                  |    10.354   |                  6.2797  |
| share C − B < 0                      |     0.71291 |                  0.51019 |
| share C − B > 0                      |     0.28709 |                  0.48931 |
| share C − B < −£5                    |     0.45761 |                  0.21395 |
| share C − B > +£5                    |     0.11175 |                  0.20486 |
| top-20 % share of behavioural saving |     0.6681  |                  0.77868 |

## Model-free shares (no usual-consumption model)

| quantity                                                    |   estimate |   ci_low |   ci_high | unit   |
|:------------------------------------------------------------|-----------:|---------:|----------:|:-------|
| share paying less, model-free (C < flat price x actual use) |     0.8632 |  0.84198 |   0.88439 | share  |
| share paying more, model-free                               |     0.1368 |  0.11561 |   0.15802 | share  |

## Descriptive breakdown (not part of the rule)

| group     | quantity                                                           |    estimate |      ci_low |     ci_high | unit   |
|:----------|:-------------------------------------------------------------------|------------:|------------:|------------:|:-------|
| ToU       | mean R_fake (all fake-window half-hours)                           |  0.13153    | -0.59356    |  0.8186     | £/yr   |
| ToU       | mean R_fake from fake High half-hours                              |  0.22135    | -0.31355    |  0.72999    | £/yr   |
| ToU       | mean R_fake from fake Low half-hours                               | -0.015009   | -0.063382   |  0.03395    | £/yr   |
| ToU       | mean R_fake from fake Normal half-hours                            | -0.074811   | -0.32128    |  0.17451    | £/yr   |
| ToU       | implied % change in fake High half-hours                           |  0.18851    | -0.26545    |  0.62572    | %      |
| ToU       | mean (actual - usual) per half-hour, fake High                     |  0.00044462 | -0.00062814 |  0.0014658  | kWh    |
| ToU       | implied % change in fake Low half-hours                            | -0.13291    | -0.56068    |  0.3097     | %      |
| ToU       | mean (actual - usual) per half-hour, fake Low                      | -0.00025432 | -0.0010762  |  0.00057711 | kWh    |
| ToU       | share of households with R_fake < 0                                |  0.47013    |  0.44025    |  0.50096    | share  |
| Std       | mean R_fake (all fake-window half-hours)                           |  0.071387   | -0.28917    |  0.45413    | £/yr   |
| Std       | mean R_fake from fake High half-hours                              |  0.032686   | -0.25362    |  0.32628    | £/yr   |
| Std       | mean R_fake from fake Low half-hours                               |  0.0028526  | -0.024319   |  0.029709   | £/yr   |
| Std       | mean R_fake from fake Normal half-hours                            |  0.035849   | -0.10844    |  0.18563    | £/yr   |
| Std       | implied % change in fake High half-hours                           |  0.025129   | -0.19966    |  0.25656    | %      |
| Std       | mean (actual - usual) per half-hour, fake High                     |  6.3861e-05 | -0.00051106 |  0.00065202 | kWh    |
| Std       | implied % change in fake Low half-hours                            |  0.022736   | -0.19659    |  0.23926    | %      |
| Std       | mean (actual - usual) per half-hour, fake Low                      |  4.7741e-05 | -0.00041435 |  0.00050282 | kWh    |
| Std       | share of households with R_fake < 0                                |  0.49963    |  0.48416    |  0.51437    | share  |
| ToU - Std | gap in mean (actual - usual) per half-hour, fake High              |  0.00038076 | -0.00081128 |  0.0015558  | kWh    |
| ToU - Std | gap in mean (actual - usual) per half-hour, fake Low               | -0.00030206 | -0.0012311  |  0.00063461 | kWh    |
| ToU - Std | gap in mean R_fake                                                 |  0.06014    | -0.75353    |  0.85845    | £/yr   |
| ToU       | mean C - B on REAL windows, refitted models (without fake windows) | -7.0511     | -8.0027     | -6.0551     | £/yr   |
| ToU       | mean C - B on REAL windows, notebook 05                            | -7.0335     | -7.9546     | -6.1266     | £/yr   |
