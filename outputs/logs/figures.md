# Stage log: figures (study plan 5.7)

- Run: 2026-12-04T13:40:21 (full data)
- Produced by `notebooks/07_figures.ipynb`; redraws saved results from notebooks 03 and 05, no new estimation
- Households: 1,038 ToU (figures 2-3), 4,071 Std (reference outline in figure 2)
- Outputs: fig1_event_study.png, fig2_bill_distributions.png, fig3_components_scatter.png

## Numbers shown in the figures

- Fig 1 High: Before + after (6 h each side), kWh per household per event:   all events: -0.042 (95% CI -0.084 to +0.000)   clean events: +0.010 (95% CI -0.015 to +0.035)
- Fig 1 Low: Before + after (6 h each side), kWh per household per event:   all events: -0.055 (95% CI -0.088 to -0.023)   clean events: -0.019 (95% CI -0.042 to +0.005)
- Fig 2 B − A: price-schedule effect: mean −£6.10 (95% CI −£6.91 to −£5.32);  74% of households below 0
- Fig 2 C − B: behavioural component: mean −£7.03 (95% CI −£7.95 to −£6.13);  71% of households below 0
- Fig 2 C − A: total bill change: mean −£13.14 (95% CI −£14.37 to −£11.97);  84% of households below 0
- Fig 3 quadrant routine helps, response helps: 52.4%
- Fig 3 quadrant routine hurts, response helps: 18.9%
- Fig 3 quadrant routine helps, response hurts: 22.1%
- Fig 3 quadrant routine hurts, response hurts: 6.6%
- Fig 3: pays more 16.3%; among them B − A > 0 68.6%, C − B < 0 27.8%; 41 households clipped to the edge
