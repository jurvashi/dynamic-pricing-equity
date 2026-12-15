# Stage log: supporting analyses (report Appendix B)

- Run: 2026-12-14T14:33:18 (SAMPLE (demonstration only, not the study's findings))
- Produced by `report.ipynb` Appendix B; runtime 32 s; peak memory of the report kernel so far 0.9 GB
- Sensitivity A under the placebo rule: PASS (the verdict under the rule fixed in advance stays PASS)
- Flat-tariff false-response check (D27, pre-set): **PASS**; uninformative by construction

## Placebo designs compared (sensitivity A)

| design                | type   |   real_events |   fake_events |   real_half_hours |   fake_half_hours |   no_control_day |   mean_controls |   median_abs_days_from_real |   mean_demand_gap |
|:----------------------|:-------|--------------:|--------------:|------------------:|------------------:|-----------------:|----------------:|----------------------------:|------------------:|
| primary (D16)         | High   |            69 |            63 |               788 |               704 |               23 |          2.1111 |                          66 |         0.0040672 |
| primary (D16)         | Low    |            92 |            85 |              1660 |              1492 |               38 |          1.6706 |                          54 |         0.0093204 |
| ≥ 1 control day (D17) | High   |            69 |            51 |               788 |               572 |                0 |          3.4902 |                          63 |         0.0064177 |
| ≥ 1 control day (D17) | Low    |            92 |            51 |              1660 |               868 |                0 |          3.3333 |                          61 |         0.008168  |

## Sensitivity A sample

| sample                    |   rows |   households |   ToU households |   half-hours |   dates |   High half-hours |   Low half-hours |
|:--------------------------|-------:|-------------:|-----------------:|-------------:|--------:|------------------:|-----------------:|
| placebo, >= 1 control day | 476791 |           50 |               25 |         9538 |     288 |               572 |              868 |

## Sensitivity A: placebo with >= 1 control day per fake event (kWh per half-hour)

| type   |       beta |        se |    ci_low |   ci_high |       p | ci_includes_0   |
|:-------|-----------:|----------:|----------:|----------:|--------:|:----------------|
| High   |  0.003316  | 0.0040342 | -0.004791 | 0.011423  | 0.41507 | True            |
| Low    | -0.0033085 | 0.0034458 | -0.010233 | 0.0036161 | 0.34169 | True            |
- Sensitivity A under the same rule: PASS (does not replace the verdict under the rule fixed in advance, PASS)

## Sensitivity B sample

| sample                                |   rows |   households |   ToU households |   half-hours |   dates |   High half-hours |   Low half-hours |
|:--------------------------------------|-------:|-------------:|-----------------:|-------------:|--------:|------------------:|-----------------:|
| real events, no pre/post Normal hours | 575569 |           50 |               25 |        11514 |     343 |               788 |             1660 |

## Sensitivity B: real events without pre/post Normal hours (effects)

| type   |      beta |        se |      ci_low |    ci_high |         p |   tou_mean_kwh |   beta_pct |   ci_low_pct |   ci_high_pct |   benchmark_pct_banales |
|:-------|----------:|----------:|------------:|-----------:|----------:|---------------:|-----------:|-------------:|--------------:|------------------------:|
| High   | -0.022593 | 0.007725  | -0.038117   | -0.0070686 | 0.0052111 |        0.20343 |    -9.9956 |    -15.78    |        -3.358 |                    -4.6 |
| Low    |  0.019397 | 0.0098508 | -0.00039908 |  0.039193  | 0.054615  |        0.20054 |    10.708  |     -0.19861 |        24.291 |                     5.7 |

## Flat-tariff false-response check (D27)

| quantity                     |   estimate |   ci_low |   ci_high | unit             |
|:-----------------------------|-----------:|---------:|----------:|:-----------------|
| Std mean C − B (behavioural) |   -0.32901 |  -3.405  |    2.6924 | £/household/year |
| Std mean |C − B|             |    6.2943  |   4.5484 |    8.3335 | £/household/year |
| ToU mean C − B, for scale    |   -9.3355  | -15.458  |   -3.88   | £/household/year |
- **False-response verdict (pre-set rule: 95% CI of Std mean C - B includes 0): PASS**. Caveat: the Std mean is one of the model's inputs, so the Std average is close to zero by construction; the check cannot detect ToU-specific bias at event times.

## Per-household behavioural component: ToU vs Std noise benchmark

| statistic                            |      ToU |   Std (model noise only) |
|:-------------------------------------|---------:|-------------------------:|
| households                           | 25       |                 25       |
| sd of C − B (£/yr)                   | 14.761   |                  8.1783  |
| mean |C − B| (£/yr)                  | 11.052   |                  6.2943  |
| share C − B < 0                      |  0.84    |                  0.56    |
| share C − B > 0                      |  0.16    |                  0.44    |
| share C − B < −£5                    |  0.48    |                  0.28    |
| share C − B > +£5                    |  0.04    |                  0.28    |
| top-20 % share of behavioural saving |  0.62719 |                  0.69778 |

## Model-free shares (no usual-consumption model)

| quantity                                                    |   estimate |   ci_low |   ci_high | unit   |
|:------------------------------------------------------------|-----------:|---------:|----------:|:-------|
| share paying less, model-free (C < flat price x actual use) |       0.88 |    0.759 |     1     | share  |
| share paying more, model-free                               |       0.12 |    0     |     0.241 | share  |

## Descriptive breakdown (not part of the rule)

| group     | quantity                                                           |   estimate |      ci_low |    ci_high | unit   |
|:----------|:-------------------------------------------------------------------|-----------:|------------:|-----------:|:-------|
| ToU       | mean R_fake (all fake-window half-hours)                           |  3.1896    |  -1.6642    |  8.6685    | £/yr   |
| ToU       | mean R_fake from fake High half-hours                              |  2.3968    |  -1.4224    |  6.7532    | £/yr   |
| ToU       | mean R_fake from fake Low half-hours                               |  0.19794   |  -0.077441  |  0.47951   | £/yr   |
| ToU       | mean R_fake from fake Normal half-hours                            |  0.59485   |  -0.70014   |  1.8729    | £/yr   |
| ToU       | implied % change in fake High half-hours                           |  2.3997    |  -1.6401    |  6.2326    | %      |
| ToU       | mean (actual - usual) per half-hour, fake High                     |  0.0050664 |  -0.0030065 |  0.014276  | kWh    |
| ToU       | implied % change in fake Low half-hours                            |  1.8874    |  -0.82234   |  4.2557    | %      |
| ToU       | mean (actual - usual) per half-hour, fake Low                      |  0.0033236 |  -0.0013022 |  0.0080513 | kWh    |
| ToU       | share of households with R_fake < 0                                |  0.4       |   0.24      |  0.6       | share  |
| Std       | mean R_fake (all fake-window half-hours)                           |  1.5823    |  -2.1636    |  5.3862    | £/yr   |
| Std       | mean R_fake from fake High half-hours                              |  1.4428    |  -1.189     |  4.2744    | £/yr   |
| Std       | mean R_fake from fake Low half-hours                               | -0.071044  |  -0.39283   |  0.25874   | £/yr   |
| Std       | mean R_fake from fake Normal half-hours                            |  0.21055   |  -1.1064    |  1.3955    | £/yr   |
| Std       | implied % change in fake High half-hours                           |  1.2033    |  -0.96077   |  3.8108    | %      |
| Std       | mean (actual - usual) per half-hour, fake High                     |  0.0030506 |  -0.0025126 |  0.0090444 | kWh    |
| Std       | implied % change in fake Low half-hours                            | -0.54675   |  -3.0665    |  1.8932    | %      |
| Std       | mean (actual - usual) per half-hour, fake Low                      | -0.0011931 |  -0.0065978 |  0.0043466 | kWh    |
| Std       | share of households with R_fake < 0                                |  0.48      |   0.28      |  0.68      | share  |
| ToU - Std | gap in mean (actual - usual) per half-hour, fake High              |  0.0020158 |  -0.008151  |  0.01266   | kWh    |
| ToU - Std | gap in mean (actual - usual) per half-hour, fake Low               |  0.0045166 |  -0.0028033 |  0.011763  | kWh    |
| ToU - Std | gap in mean R_fake                                                 |  1.6073    |  -4.8711    |  8.1541    | £/yr   |
| ToU       | mean C - B on REAL windows, refitted models (without fake windows) | -7.4651    | -14.108     | -1.3823    | £/yr   |
| ToU       | mean C - B on REAL windows, §6.3 B                                 | -9.3355    | -15.458     | -3.88      | £/yr   |
