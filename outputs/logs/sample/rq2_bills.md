# Stage log: rq2_bills

- Run: 2026-12-07T21:58:22 (SAMPLE (demonstration only, not the study's findings))
- Produced by `report.ipynb` §6.4 (formerly `notebooks/05_rq2_bills.ipynb`); runtime 48 s; peak memory of the report kernel so far 0.9 GB
- Households: 25 ToU, 25 Std (coverage >= 90%); bills over each household's valid half-hours, scaled to a year (17,520 / n); usual = model value in 251,967 event-window half-hours, actual elsewhere
- False-response verdict: **PASS**; all results are associations (RQ1 placebo FAIL)

## Flat-tariff false-response check (D27)

| quantity                     |   estimate |   ci_low |   ci_high | unit             |
|:-----------------------------|-----------:|---------:|----------:|:-----------------|
| Std mean C − B (behavioural) |     -0.329 |   -3.405 |     2.692 | £/household/year |
| Std mean |C − B|             |      6.294 |    4.548 |     8.334 | £/household/year |
| ToU mean C − B, for scale    |     -9.336 |  -15.46  |    -3.88  | £/household/year |
- **False-response verdict (pre-set rule: 95% CI of Std mean C - B includes 0): PASS**. Caveat: the Std mean is one of the model's inputs, so the Std average is close to zero by construction; the check cannot detect ToU-specific bias at event times.

## Agreement with RQ1 (D28): implied % change in use during High/Low half-hours

| type   | group   |   implied_change_pct |   ci_low |   ci_high |   rq1_beta_pct |   rq1_ci_low_pct |   rq1_ci_high_pct |   agrees_with_rq1 |
|:-------|:--------|---------------------:|---------:|----------:|---------------:|-----------------:|------------------:|------------------:|
| High   | ToU     |              -8.875  |  -15.68  |    -3.857 |         -10.14 |          -15.97  |            -3.439 |                 1 |
| High   | Std     |               0.4667 |   -1.637 |     2.313 |         -10.14 |          -15.97  |            -3.439 |               nan |
| Low    | ToU     |              11.99   |    3.602 |    22.98  |          10.6  |           -0.246 |            24.09  |                 1 |
| Low    | Std     |              -0.982  |   -3.212 |     1.61  |          10.6  |           -0.246 |            24.09  |               nan |

## ToU bill decomposition (25 households; household bootstrap 2,000 draws)

| quantity                                                                |   estimate |      ci_low |    ci_high | unit   |
|:------------------------------------------------------------------------|-----------:|------------:|-----------:|:-------|
| Bill A: usual use, flat price                                           |   450.6    | 344.6       | 555.5      | £/yr   |
| Bill B: usual use, dynamic prices                                       |   446.8    | 340.9       | 551.3      | £/yr   |
| Bill C: actual use, dynamic prices                                      |   437.5    | 332         | 541.2      | £/yr   |
| B − A: price-schedule effect (mean)                                     |    -3.717  |  -7.281     |  -0.005527 | £/yr   |
| C − B: behavioural component (mean)                                     |    -9.336  | -15.46      |  -3.88     | £/yr   |
| C − A: total change (mean)                                              |   -13.05   | -20.89      |  -6.335    | £/yr   |
| H2a: share paying less (C − A < 0)                                      |     0.88   |   0.76      |   1        | share  |
| H2a: share of mean saving from the schedule, mean(B − A) / mean(C − A)  |     0.2848 |   0.0009789 |   0.5457   | ratio  |
| share with schedule saving (B − A < 0)                                  |     0.64   |   0.44      |   0.8      | share  |
| H2b: share with behavioural saving (C − B < 0)                          |     0.84   |   0.68      |   0.96     | share  |
| H2b: share whose behaviour raised the bill (C − B > 0)                  |     0.16   |   0.04      |   0.32     | share  |
| H2b: share of all behavioural saving from the top 20 % of households    |     0.6272 |   0.4616    |   0.7508   | share  |
| H2c: share paying more (C − A > 0)                                      |     0.12   |   0         |   0.24     | share  |
| H2c: among those paying more, share with behavioural saving (C − B < 0) |     0.3333 |   0         |   1        | share  |
| median B − A                                                            |    -3.212  |  -4.976     |   0.6862   | £/yr   |
| median C − B                                                            |    -4.903  | -12.51      |  -1.376    | £/yr   |
| median C − A                                                            |    -8.115  | -15.74      |  -3.864    | £/yr   |

## Per-household behavioural component: ToU vs Std noise benchmark

| statistic                            |     ToU |   Std (model noise only) |
|:-------------------------------------|--------:|-------------------------:|
| households                           | 25      |                  25      |
| sd of C − B (£/yr)                   | 14.76   |                   8.178  |
| mean |C − B| (£/yr)                  | 11.05   |                   6.294  |
| share C − B < 0                      |  0.84   |                   0.56   |
| share C − B > 0                      |  0.16   |                   0.44   |
| share C − B < −£5                    |  0.48   |                   0.28   |
| share C − B > +£5                    |  0.04   |                   0.28   |
| top-20 % share of behavioural saving |  0.6272 |                   0.6978 |

## Model-free shares (no usual-consumption model)

| quantity                                                    |   estimate |   ci_low |   ci_high | unit   |
|:------------------------------------------------------------|-----------:|---------:|----------:|:-------|
| share paying less, model-free (C < flat price x actual use) |       0.88 |    0.759 |     1     | share  |
| share paying more, model-free                               |       0.12 |    0     |     0.241 | share  |

## ToU components by quintile of consumption pattern (£/household/year)

| feature                         |   quintile |   households |   lower_edge |   upper_edge | component   |   mean_gbp_year |   ci_low |   ci_high |
|:--------------------------------|-----------:|-------------:|-------------:|-------------:|:------------|----------------:|---------:|----------:|
| annual usual use                |          1 |            5 |      nan     |    1,253     | B − A       |        -2.76    |  -4.068  |   -0.969  |
| annual usual use                |          1 |            5 |      nan     |    1,253     | C − B       |        -5.001   |  -9.178  |   -1.525  |
| annual usual use                |          1 |            5 |      nan     |    1,253     | C − A       |        -7.761   | -11.54   |   -4.832  |
| annual usual use                |          2 |            5 |    1,253     |    2,417     | B − A       |        -0.5125  |  -2.864  |    1.333  |
| annual usual use                |          2 |            5 |    1,253     |    2,417     | C − B       |        -7.746   | -15.88   |    0.2168 |
| annual usual use                |          2 |            5 |    1,253     |    2,417     | C − A       |        -8.259   | -16.55   |   -1.26   |
| annual usual use                |          3 |            5 |    2,417     |    3,198     | B − A       |        -1.809   |  -6.635  |    2.968  |
| annual usual use                |          3 |            5 |    2,417     |    3,198     | C − B       |       -12.89    | -30.26   |   -0.6113 |
| annual usual use                |          3 |            5 |    2,417     |    3,198     | C − A       |       -14.7     | -34.83   |   -2.528  |
| annual usual use                |          4 |            5 |    3,198     |    4,889     | B − A       |         0.03505 | -12.58   |   13.66   |
| annual usual use                |          4 |            5 |    3,198     |    4,889     | C − B       |       -17.43    | -35.58   |   -4.025  |
| annual usual use                |          4 |            5 |    3,198     |    4,889     | C − A       |       -17.4     | -47.56   |    8.308  |
| annual usual use                |          5 |            5 |    4,889     |      nan     | B − A       |       -13.54    | -19.83   |   -5.29   |
| annual usual use                |          5 |            5 |    4,889     |      nan     | C − B       |        -3.606   | -12.73   |    7.639  |
| annual usual use                |          5 |            5 |    4,889     |      nan     | C − A       |       -17.14    | -25.38   |   -6.247  |
| evening-peak share of usual use |          1 |            5 |      nan     |        0.199 | B − A       |        -5.12    |  -9.706  |   -1.181  |
| evening-peak share of usual use |          1 |            5 |      nan     |        0.199 | C − B       |         3.505   |  -0.7699 |   10.31   |
| evening-peak share of usual use |          1 |            5 |      nan     |        0.199 | C − A       |        -1.615   |  -4.212  |    1.256  |
| evening-peak share of usual use |          2 |            5 |        0.199 |        0.214 | B − A       |        -7.328   | -16.65   |    0.9418 |
| evening-peak share of usual use |          2 |            5 |        0.199 |        0.214 | C − B       |        -9.545   | -15.08   |   -5.139  |
| evening-peak share of usual use |          2 |            5 |        0.199 |        0.214 | C − A       |       -16.87    | -24.24   |   -9.139  |
| evening-peak share of usual use |          3 |            5 |        0.214 |        0.226 | B − A       |        -7.534   | -14.06   |   -2.059  |
| evening-peak share of usual use |          3 |            5 |        0.214 |        0.226 | C − B       |       -14.55    | -32.13   |   -3.167  |
| evening-peak share of usual use |          3 |            5 |        0.214 |        0.226 | C − A       |       -22.08    | -38.27   |   -9.078  |
| evening-peak share of usual use |          4 |            5 |        0.226 |        0.248 | B − A       |        -6.325   | -13.82   |   -0.1847 |
| evening-peak share of usual use |          4 |            5 |        0.226 |        0.248 | C − B       |       -18.32    | -35.05   |   -4.133  |
| evening-peak share of usual use |          4 |            5 |        0.226 |        0.248 | C − A       |       -24.65    | -48.01   |   -8.297  |
| evening-peak share of usual use |          5 |            5 |        0.248 |      nan     | B − A       |         7.723   |   1.564  |   15.77   |
| evening-peak share of usual use |          5 |            5 |        0.248 |      nan     | C − B       |        -7.764   | -13.84   |   -2.379  |
| evening-peak share of usual use |          5 |            5 |        0.248 |      nan     | C − A       |        -0.04157 |  -9.568  |   12.48   |
