# Stage log: figures (study plan 5.7)

- Run: 2026-12-05T20:07:24 (SAMPLE (demonstration only, not the study's findings))
- Produced by `notebooks/07_figures.ipynb`; redraws saved results from notebooks 03 and 05, no new estimation
- Households: 25 ToU (figures 2-3), 25 Std (reference outline in figure 2)
- Outputs: fig1_event_study.png, fig2_bill_distributions.png, fig3_components_scatter.png

## Numbers shown in the figures

- Fig 1 High: Before + after (6 h each side), kWh per household per event:   all events: -0.189 (95% CI -0.364 to -0.013)   clean events: -0.072 (95% CI -0.226 to +0.083)
- Fig 1 Low: Before + after (6 h each side), kWh per household per event:   all events: -0.009 (95% CI -0.196 to +0.178)   clean events: +0.087 (95% CI -0.061 to +0.235)
- Fig 2 B − A: price-schedule effect: mean −£3.72 (95% CI −£7.28 to −£0.01);  64% of households below 0
- Fig 2 C − B: behavioural component: mean −£9.34 (95% CI −£15.46 to −£3.88);  84% of households below 0
- Fig 2 C − A: total bill change: mean −£13.05 (95% CI −£20.89 to −£6.34);  88% of households below 0
- Fig 3 quadrant routine helps, response helps: 52.0%
- Fig 3 quadrant routine hurts, response helps: 32.0%
- Fig 3 quadrant routine helps, response hurts: 12.0%
- Fig 3 quadrant routine hurts, response hurts: 4.0%
- Fig 3: pays more 12.0%; among them B − A > 0 66.7%, C − B < 0 33.3%; 4 households clipped to the edge
