# Stage log: robustness (study plan 5.6; D30-D32)

- Run: 2026-12-07T21:59:13 (SAMPLE (demonstration only, not the study's findings))
- Produced by `report.ipynb` §6.5 (formerly `notebooks/06_robustness.ipynb`); runtime 27 s; peak memory of the report kernel so far 0.9 GB
- Variants: main_check (coverage 0.9, window ±6 h), cov80 (coverage 0.8, window ±6 h), cov95 (coverage 0.95, window ±6 h), win3 (coverage 0.9, window ±3 h)
- Fixed: DiD spec and two-way clustering; ridge alpha = 0.01 (notebook 04); D26 scaling; bootstrap 2,000 draws (seed 20131)
- D31 holds in 23 of 27 (quantity, variant) cells

## Samples per variant

| variant    |   coverage |   window_hours |   DiD rows |   DiD households |   ToU households |   Std households |   event-window half-hours |   predicted ToU window half-hours |   DiD seconds |   total seconds |
|:-----------|-----------:|---------------:|-----------:|-----------------:|-----------------:|-----------------:|--------------------------:|----------------------------------:|--------------:|----------------:|
| main_check |       0.9  |              6 |     705152 |               50 |               25 |               25 |                      5040 |                            125984 |             1 |               6 |
| cov80      |       0.8  |              6 |     705152 |               50 |               25 |               25 |                      5040 |                            125984 |             1 |               6 |
| cov95      |       0.95 |              6 |     705152 |               50 |               25 |               25 |                      5040 |                            125984 |             1 |               6 |
| win3       |       0.9  |              3 |     613772 |               50 |               25 |               25 |                      3762 |                             94037 |             1 |               6 |

## Estimates by variant (main = notebooks 02/05)

| quantity                            |   estimate |       ci_low |    ci_high | variant   |   main_estimate |   diff_vs_main |   holds |
|:------------------------------------|-----------:|-------------:|-----------:|:----------|----------------:|---------------:|--------:|
| β_H (kWh per half-hour)             |  -0.022947 |  -0.038648   | -0.007245  | main      |       -0.022947 |     0          |     nan |
| β_H (kWh per half-hour)             |  -0.022947 |  -0.038648   | -0.007245  | cov80     |       -0.022947 |     1.068e-12  |       1 |
| β_H (kWh per half-hour)             |  -0.022947 |  -0.038648   | -0.007245  | cov95     |       -0.022947 |     1.068e-12  |       1 |
| β_H (kWh per half-hour)             |  -0.023333 |  -0.036662   | -0.010004  | win3      |       -0.022947 |    -0.00038621 |       1 |
| β_H (% of usual use)                | -10.136    | -15.965      | -3.4389    | main      |      -10.136    |     0          |     nan |
| β_H (% of usual use)                | -10.136    | -15.965      | -3.4389    | cov80     |      -10.136    |    -2.653e-09  |       1 |
| β_H (% of usual use)                | -10.136    | -15.965      | -3.4389    | cov95     |      -10.136    |    -2.653e-09  |       1 |
| β_H (% of usual use)                | -10.289    | -15.27       | -4.687     | win3      |      -10.136    |    -0.15305    |       1 |
| β_L (kWh per half-hour)             |   0.019215 |  -0.00049456 |  0.038925  | main      |        0.019215 |     0          |     nan |
| β_L (kWh per half-hour)             |   0.019215 |  -0.00049456 |  0.038925  | cov80     |        0.019215 |     2.5448e-12 |       0 |
| β_L (kWh per half-hour)             |   0.019215 |  -0.00049456 |  0.038925  | cov95     |        0.019215 |     2.5447e-12 |       0 |
| β_L (kWh per half-hour)             |   0.018991 |   0.0003645  |  0.037617  | win3      |        0.019215 |    -0.00022482 |       1 |
| β_L (% of usual use)                |  10.597    |  -0.24601    | 24.086     | main      |       10.597    |     0          |     nan |
| β_L (% of usual use)                |  10.597    |  -0.24601    | 24.086     | cov80     |       10.597    |    -1.0397e-09 |       0 |
| β_L (% of usual use)                |  10.597    |  -0.24601    | 24.086     | cov95     |       10.597    |    -1.0398e-09 |       0 |
| β_L (% of usual use)                |  10.46     |   0.18209    | 23.089     | win3      |       10.597    |    -0.13696    |       1 |
| mean B − A (price schedule)         |  -3.7169   |  -7.2814     | -0.0055266 | main      |       -3.7169   |     0          |     nan |
| mean B − A (price schedule)         |  -3.7169   |  -7.2814     | -0.0055266 | cov80     |       -3.7169   |    -2.8615e-10 |       1 |
| mean B − A (price schedule)         |  -3.7169   |  -7.2814     | -0.0055266 | cov95     |       -3.7169   |    -2.8608e-10 |       1 |
| mean B − A (price schedule)         |  -3.7425   |  -7.3303     | -0.045206  | win3      |       -3.7169   |    -0.025524   |       1 |
| mean C − B (behaviour)              |  -9.3355   | -15.458      | -3.88      | main      |       -9.3355   |     0          |     nan |
| mean C − B (behaviour)              |  -9.3355   | -15.458      | -3.88      | cov80     |       -9.3355   |    -4.7544e-10 |       1 |
| mean C − B (behaviour)              |  -9.3355   | -15.458      | -3.88      | cov95     |       -9.3355   |    -4.7549e-10 |       1 |
| mean C − B (behaviour)              |  -8.812    | -14.894      | -3.6311    | win3      |       -9.3355   |     0.52352    |       1 |
| mean C − A (total)                  | -13.052    | -20.886      | -6.3353    | main      |      -13.052    |     0          |     nan |
| mean C − A (total)                  | -13.052    | -20.886      | -6.3353    | cov80     |      -13.052    |     4.2384e-09 |       1 |
| mean C − A (total)                  | -13.052    | -20.886      | -6.3353    | cov95     |      -13.052    |     4.2384e-09 |       1 |
| mean C − A (total)                  | -12.554    | -20.242      | -5.6745    | win3      |      -13.052    |     0.498      |       1 |
| share of ToU households paying less |   0.88     |   0.76       |  1         | main      |        0.88     |     0          |     nan |
| share of ToU households paying less |   0.88     |   0.76       |  1         | cov80     |        0.88     |     0          |       1 |
| share of ToU households paying less |   0.88     |   0.76       |  1         | cov95     |        0.88     |     0          |       1 |
| share of ToU households paying less |   0.84     |   0.68       |  0.96      | win3      |        0.88     |    -0.04       |       1 |
| schedule share of the mean saving   |   0.28477  |   0.0009789  |  0.54567   | main      |        0.28477  |     0          |     nan |
| schedule share of the mean saving   |   0.28477  |   0.0009789  |  0.54567   | cov80     |        0.28477  |     2.2748e-12 |       1 |
| schedule share of the mean saving   |   0.28477  |   0.0009789  |  0.54567   | cov95     |        0.28477  |     2.2698e-12 |       1 |
| schedule share of the mean saving   |   0.2981   |   0.0058857  |  0.56299   | win3      |        0.28477  |     0.013329   |       1 |

## D31 verdict: holds (same sign as main and 95 % CI excludes 0)

| quantity                            | cov80   | cov95   | win3   |
|:------------------------------------|:--------|:--------|:-------|
| β_H (kWh per half-hour)             | True    | True    | True   |
| β_H (% of usual use)                | True    | True    | True   |
| β_L (kWh per half-hour)             | False   | False   | True   |
| β_L (% of usual use)                | False   | False   | True   |
| mean B − A (price schedule)         | True    | True    | True   |
| mean C − B (behaviour)              | True    | True    | True   |
| mean C − A (total)                  | True    | True    | True   |
| share of ToU households paying less | True    | True    | True   |
| schedule share of the mean saving   | True    | True    | True   |
