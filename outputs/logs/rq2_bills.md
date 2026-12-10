# Stage log: rq2_bills

- Run: 2026-12-09T16:21:17 (full data)
- Produced by `report.ipynb` §6.3 B (formerly `notebooks/05_rq2_bills.ipynb`); runtime 56 s; peak memory of the report kernel so far 11.0 GB
- Households: 1,038 ToU, 4,071 Std (coverage >= 90%); bills over each household's valid half-hours, scaled to a year (17,520 / n); usual = model value in 25,708,628 event-window half-hours, actual elsewhere
- False-response verdict: **PASS**; all results are associations (RQ1 placebo FAIL)

## Flat-tariff false-response check (D27)

| quantity                     |   estimate |   ci_low |   ci_high | unit             |
|:-----------------------------|-----------:|---------:|----------:|:-----------------|
| Std mean C − B (behavioural) |   0.007317 |  -0.2754 |    0.3012 | £/household/year |
| Std mean |C − B|             |   6.28     |   6.053  |    6.509  | £/household/year |
| ToU mean C − B, for scale    |  -7.034    |  -7.955  |   -6.127  | £/household/year |
- **False-response verdict (pre-set rule: 95% CI of Std mean C - B includes 0): PASS**. Caveat: the Std mean is one of the model's inputs, so the Std average is close to zero by construction; the check cannot detect ToU-specific bias at event times.

## Agreement with RQ1 (D28): implied % change in use during High/Low half-hours

| type   | group   |   implied_change_pct |   ci_low |   ci_high |   rq1_beta_pct |   rq1_ci_low_pct |   rq1_ci_high_pct |   agrees_with_rq1 |
|:-------|:--------|---------------------:|---------:|----------:|---------------:|-----------------:|------------------:|------------------:|
| High   | ToU     |            -6.174    |  -6.9    |   -5.461  |         -6.508 |           -7.721 |            -5.263 |                 1 |
| High   | Std     |             0.007263 |  -0.178  |    0.2035 |         -6.508 |           -7.721 |            -5.263 |               nan |
| Low    | ToU     |             6.658    |   5.766  |    7.585  |          5.83  |            4.056 |             7.666 |                 1 |
| Low    | Std     |             0.007527 |  -0.1821 |    0.1952 |          5.83  |            4.056 |             7.666 |               nan |

## ToU bill decomposition (1,038 households; household bootstrap 2,000 draws)

| quantity                                                                |   estimate |   ci_low |   ci_high | unit   |
|:------------------------------------------------------------------------|-----------:|---------:|----------:|:-------|
| Bill A: usual use, flat price                                           |   488.5    | 468.5    |  509.2    | £/yr   |
| Bill B: usual use, dynamic prices                                       |   482.4    | 462.5    |  502.9    | £/yr   |
| Bill C: actual use, dynamic prices                                      |   475.4    | 455.5    |  495.6    | £/yr   |
| B − A: price-schedule effect (mean)                                     |    -6.102  |  -6.912  |   -5.324  | £/yr   |
| C − B: behavioural component (mean)                                     |    -7.034  |  -7.955  |   -6.127  | £/yr   |
| C − A: total change (mean)                                              |   -13.14   | -14.37   |  -11.97   | £/yr   |
| H2a: share paying less (C − A < 0)                                      |     0.8372 |   0.8141 |    0.8603 | share  |
| H2a: share of mean saving from the schedule, mean(B − A) / mean(C − A)  |     0.4646 |   0.4177 |    0.5114 | ratio  |
| share with schedule saving (B − A < 0)                                  |     0.7447 |   0.7187 |    0.7707 | share  |
| H2b: share with behavioural saving (C − B < 0)                          |     0.7129 |   0.685  |    0.7389 | share  |
| H2b: share whose behaviour raised the bill (C − B > 0)                  |     0.2871 |   0.2611 |    0.315  | share  |
| H2b: share of all behavioural saving from the top 20 % of households    |     0.6681 |   0.6424 |    0.6943 | share  |
| H2c: share paying more (C − A > 0)                                      |     0.1628 |   0.1397 |    0.1859 | share  |
| H2c: among those paying more, share with behavioural saving (C − B < 0) |     0.2781 |   0.2126 |    0.3432 | share  |
| median B − A                                                            |    -4.715  |  -5.397  |   -4.037  | £/yr   |
| median C − B                                                            |    -4.173  |  -4.742  |   -3.514  | £/yr   |
| median C − A                                                            |    -9.692  | -10.86   |   -8.682  | £/yr   |

## Per-household behavioural component: ToU vs Std noise benchmark

| statistic                            |        ToU |   Std (model noise only) |
|:-------------------------------------|-----------:|-------------------------:|
| households                           | 1,038      |               4,071      |
| sd of C − B (£/yr)                   |    15.14   |                   9.713  |
| mean |C − B| (£/yr)                  |    10.35   |                   6.28   |
| share C − B < 0                      |     0.7129 |                   0.5102 |
| share C − B > 0                      |     0.2871 |                   0.4893 |
| share C − B < −£5                    |     0.4576 |                   0.214  |
| share C − B > +£5                    |     0.1118 |                   0.2049 |
| top-20 % share of behavioural saving |     0.6681 |                   0.7787 |

## Model-free shares (no usual-consumption model)

| quantity                                                    |   estimate |   ci_low |   ci_high | unit   |
|:------------------------------------------------------------|-----------:|---------:|----------:|:-------|
| share paying less, model-free (C < flat price x actual use) |     0.8632 |   0.842  |    0.8844 | share  |
| share paying more, model-free                               |     0.1368 |   0.1156 |    0.158  | share  |

## ToU components by quintile of consumption pattern (£/household/year)

| feature                         |   quintile |   households |   lower_edge |   upper_edge | component   |   mean_gbp_year |   ci_low |   ci_high |
|:--------------------------------|-----------:|-------------:|-------------:|-------------:|:------------|----------------:|---------:|----------:|
| annual usual use                |          1 |          208 |      nan     |    1,651     | B − A       |          -2.088 |   -2.628 |    -1.554 |
| annual usual use                |          1 |          208 |      nan     |    1,651     | C − B       |          -2.784 |   -3.663 |    -1.953 |
| annual usual use                |          1 |          208 |      nan     |    1,651     | C − A       |          -4.872 |   -5.759 |    -3.985 |
| annual usual use                |          2 |          207 |    1,651     |    2,479     | B − A       |          -2.884 |   -3.769 |    -2.008 |
| annual usual use                |          2 |          207 |    1,651     |    2,479     | C − B       |          -4.03  |   -5.076 |    -3.087 |
| annual usual use                |          2 |          207 |    1,651     |    2,479     | C − A       |          -6.914 |   -8.163 |    -5.581 |
| annual usual use                |          3 |          208 |    2,479     |    3,372     | B − A       |          -5.051 |   -6.03  |    -4.054 |
| annual usual use                |          3 |          208 |    2,479     |    3,372     | C − B       |          -6.02  |   -7.762 |    -4.423 |
| annual usual use                |          3 |          208 |    2,479     |    3,372     | C − A       |         -11.07  |  -12.9   |    -9.302 |
| annual usual use                |          4 |          207 |    3,372     |    4,746     | B − A       |          -6.232 |   -7.719 |    -4.665 |
| annual usual use                |          4 |          207 |    3,372     |    4,746     | C − B       |         -10.27  |  -12.43  |    -8.305 |
| annual usual use                |          4 |          207 |    3,372     |    4,746     | C − A       |         -16.5   |  -18.9   |   -14.16  |
| annual usual use                |          5 |          208 |    4,746     |      nan     | B − A       |         -14.24  |  -17.51  |   -10.98  |
| annual usual use                |          5 |          208 |    4,746     |      nan     | C − B       |         -12.07  |  -15.41  |    -8.727 |
| annual usual use                |          5 |          208 |    4,746     |      nan     | C − A       |         -26.31  |  -31.08  |   -21.7   |
| evening-peak share of usual use |          1 |          208 |      nan     |        0.201 | B − A       |         -14.57  |  -17.15  |   -12.29  |
| evening-peak share of usual use |          1 |          208 |      nan     |        0.201 | C − B       |          -4.425 |   -6.37  |    -2.404 |
| evening-peak share of usual use |          1 |          208 |      nan     |        0.201 | C − A       |         -18.99  |  -22.29  |   -15.74  |
| evening-peak share of usual use |          2 |          207 |        0.201 |        0.222 | B − A       |          -9.154 |  -10.56  |    -7.762 |
| evening-peak share of usual use |          2 |          207 |        0.201 |        0.222 | C − B       |          -7.166 |   -9.198 |    -5.362 |
| evening-peak share of usual use |          2 |          207 |        0.201 |        0.222 | C − A       |         -16.32  |  -18.64  |   -14.14  |
| evening-peak share of usual use |          3 |          208 |        0.222 |        0.241 | B − A       |          -6.204 |   -7.536 |    -4.832 |
| evening-peak share of usual use |          3 |          208 |        0.222 |        0.241 | C − B       |          -8.553 |  -11     |    -6.229 |
| evening-peak share of usual use |          3 |          208 |        0.222 |        0.241 | C − A       |         -14.76  |  -17.9   |   -11.79  |
| evening-peak share of usual use |          4 |          207 |        0.241 |        0.265 | B − A       |          -3.309 |   -4.595 |    -2.07  |
| evening-peak share of usual use |          4 |          207 |        0.241 |        0.265 | C − B       |          -7.849 |   -9.853 |    -5.939 |
| evening-peak share of usual use |          4 |          207 |        0.241 |        0.265 | C − A       |         -11.16  |  -13.42  |    -8.895 |
| evening-peak share of usual use |          5 |          208 |        0.265 |      nan     | B − A       |           2.723 |    1.198 |     4.44  |
| evening-peak share of usual use |          5 |          208 |        0.265 |      nan     | C − B       |          -7.179 |   -9.127 |    -5.301 |
| evening-peak share of usual use |          5 |          208 |        0.265 |      nan     | C − A       |          -4.456 |   -6.946 |    -1.828 |
