# Stage log: robustness (study plan 5.6; D30-D32)

- Run: 2026-12-09T15:28:52 (full data)
- Produced by `report.ipynb` §6.5 (formerly `notebooks/06_robustness.ipynb`); runtime 1,076 s; peak memory of the report kernel so far 11.8 GB
- Variants: cov80 (coverage 0.8, window ±6 h), cov95 (coverage 0.95, window ±6 h), win3 (coverage 0.9, window ±3 h)
- Fixed: DiD spec and two-way clustering; ridge alpha = 0.01 (notebook 04); D26 scaling; bootstrap 2,000 draws (seed 20131)
- D31 holds in 27 of 27 (quantity, variant) cells

## Samples per variant

| variant   |   coverage |   window_hours |   DiD rows |   DiD households |   ToU households |   Std households |   event-window half-hours |   predicted ToU window half-hours |   DiD seconds |   total seconds |
|:----------|-----------:|---------------:|-----------:|-----------------:|-----------------:|-----------------:|--------------------------:|----------------------------------:|--------------:|----------------:|
| cov80     |       0.8  |              6 |   72891106 |             5184 |             1046 |             4138 |                      5040 |                           5257873 |           288 |             338 |
| cov95     |       0.95 |              6 |   71413057 |             5066 |             1032 |             4034 |                      5040 |                           5197877 |           315 |             362 |
| win3      |       0.9  |              3 |   62643423 |             5109 |             1038 |             4071 |                      3762 |                           3900168 |           320 |             375 |

## Estimates by variant (main = notebooks 02/05)

| quantity                            |   estimate |      ci_low |    ci_high | variant   |   main_estimate |   diff_vs_main |   holds |
|:------------------------------------|-----------:|------------:|-----------:|:----------|----------------:|---------------:|--------:|
| β_H (kWh per half-hour)             |  -0.015549 |  -0.018689  |  -0.01241  | main      |       -0.015549 |     0          |     nan |
| β_H (kWh per half-hour)             |  -0.015631 |  -0.018771  |  -0.012491 | cov80     |       -0.015549 |    -8.1304e-05 |       1 |
| β_H (kWh per half-hour)             |  -0.01561  |  -0.018781  |  -0.012438 | cov95     |       -0.015549 |    -6.0112e-05 |       1 |
| β_H (kWh per half-hour)             |  -0.015083 |  -0.018149  |  -0.012016 | win3      |       -0.015549 |     0.00046676 |       1 |
| β_H (% of usual use)                |  -6.5079   |  -7.7206    |  -5.263    | main      |       -6.5079   |     0          |     nan |
| β_H (% of usual use)                |  -6.5334   |  -7.7443    |  -5.2903   | cov80     |       -6.5079   |    -0.02548    |       1 |
| β_H (% of usual use)                |  -6.5408   |  -7.7666    |  -5.2821   | cov95     |       -6.5079   |    -0.032898   |       1 |
| β_H (% of usual use)                |  -6.3249   |  -7.5142    |  -5.1047   | win3      |       -6.5079   |     0.183      |       1 |
| β_L (kWh per half-hour)             |   0.011559 |   0.0081791 |   0.014939 | main      |        0.011559 |     0          |     nan |
| β_L (kWh per half-hour)             |   0.011562 |   0.0082    |   0.014924 | cov80     |        0.011559 |     2.969e-06  |       1 |
| β_L (kWh per half-hour)             |   0.011589 |   0.0081902 |   0.014988 | cov95     |        0.011559 |     3.0339e-05 |       1 |
| β_L (kWh per half-hour)             |   0.01202  |   0.0088064 |   0.015233 | win3      |        0.011559 |     0.00046065 |       1 |
| β_L (% of usual use)                |   5.8301   |   4.0562    |   7.6655   | main      |        5.8301   |     0          |     nan |
| β_L (% of usual use)                |   5.8257   |   4.0629    |   7.6493   | cov80     |        5.8301   |    -0.0043523  |       1 |
| β_L (% of usual use)                |   5.8519   |   4.0657    |   7.7004   | cov95     |        5.8301   |     0.021783   |       1 |
| β_L (% of usual use)                |   6.0765   |   4.3809    |   7.8282   | win3      |        5.8301   |     0.24646    |       1 |
| mean B − A (price schedule)         |  -6.1023   |  -6.9117    |  -5.3235   | main      |       -6.1023   |     0          |     nan |
| mean B − A (price schedule)         |  -6.0935   |  -6.9056    |  -5.2359   | cov80     |       -6.1023   |     0.008759   |       1 |
| mean B − A (price schedule)         |  -6.0661   |  -6.8779    |  -5.2771   | cov95     |       -6.1023   |     0.036193   |       1 |
| mean B − A (price schedule)         |  -6.0885   |  -6.9005    |  -5.3144   | win3      |       -6.1023   |     0.013769   |       1 |
| mean C − B (behaviour)              |  -7.0335   |  -7.9546    |  -6.1266   | main      |       -7.0335   |     0          |     nan |
| mean C − B (behaviour)              |  -7.0878   |  -8.0114    |  -6.1637   | cov80     |       -7.0335   |    -0.054261   |       1 |
| mean C − B (behaviour)              |  -7.0652   |  -8.0158    |  -6.1811   | cov95     |       -7.0335   |    -0.031635   |       1 |
| mean C − B (behaviour)              |  -6.8128   |  -7.6955    |  -5.9357   | win3      |       -7.0335   |     0.22078    |       1 |
| mean C − A (total)                  | -13.136    | -14.366     | -11.968    | main      |      -13.136    |     0          |     nan |
| mean C − A (total)                  | -13.181    | -14.393     | -11.87     | cov80     |      -13.136    |    -0.045503   |       1 |
| mean C − A (total)                  | -13.131    | -14.42      | -11.951    | cov95     |      -13.136    |     0.0045576  |       1 |
| mean C − A (total)                  | -12.901    | -14.115     | -11.764    | win3      |      -13.136    |     0.23455    |       1 |
| share of ToU households paying less |   0.83719  |   0.81407   |   0.86031  | main      |        0.83719  |     0          |     nan |
| share of ToU households paying less |   0.83748  |   0.81358   |   0.85851  | cov80     |        0.83719  |     0.0002892  |       1 |
| share of ToU households paying less |   0.83721  |   0.81492   |   0.85853  | cov95     |        0.83719  |     2.2404e-05 |       1 |
| share of ToU households paying less |   0.83622  |   0.81407   |   0.85934  | win3      |        0.83719  |    -0.00096339 |       1 |
| schedule share of the mean saving   |   0.46455  |   0.41766   |   0.5114   | main      |        0.46455  |     0          |     nan |
| schedule share of the mean saving   |   0.46229  |   0.41563   |   0.50879  | cov80     |        0.46455  |    -0.0022682  |       1 |
| schedule share of the mean saving   |   0.46196  |   0.41534   |   0.50906  | cov95     |        0.46455  |    -0.002595   |       1 |
| schedule share of the mean saving   |   0.47193  |   0.42438   |   0.51895  | win3      |        0.46455  |     0.0073784  |       1 |

## D31 verdict: holds (same sign as main and 95 % CI excludes 0)

| quantity                            | cov80   | cov95   | win3   |
|:------------------------------------|:--------|:--------|:-------|
| β_H (kWh per half-hour)             | True    | True    | True   |
| β_H (% of usual use)                | True    | True    | True   |
| β_L (kWh per half-hour)             | True    | True    | True   |
| β_L (% of usual use)                | True    | True    | True   |
| mean B − A (price schedule)         | True    | True    | True   |
| mean C − B (behaviour)              | True    | True    | True   |
| mean C − A (total)                  | True    | True    | True   |
| share of ToU households paying less | True    | True    | True   |
| schedule share of the mean saving   | True    | True    | True   |
