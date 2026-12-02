# Who Gains from Dynamic Pricing? — Research Study Plan

Nov 12, 2026 · Rohit

## 1. Motivation and Problem Statement

Dynamic pricing is a strategy in which prices rise when demand is high and fall when demand is lower. Uber surge pricing and fluctuating online prices are familiar examples. Dynamic pricing can smooth demand, improve capacity utilization, and reward customers who can modify their buying behavior. However, customers with less flexibility may have little choice but to pay higher prices.

Electricity is a particularly important case. Utilities are increasingly adopting dynamic tariffs to reduce peak demand and better accommodate variable renewable energy sources such as wind and solar. These tariffs encourage households to shift or reduce electricity use during high-price periods, but the ability to do so varies across households. Flexible work schedules and programmable appliances can make shifting easier, while fixed work schedules, older appliances, or medical equipment can make it more difficult. Since electricity is essential, households cannot always avoid higher prices simply by reducing consumption.

This project examines who benefits and who is disadvantaged under dynamic electricity pricing. A London trial found that households in different socioeconomic groups reduced electricity consumption by similar amounts when prices increased ([Schofield et al., 2014](https://spiral.imperial.ac.uk/entities/publication/4322e7bf-0c73-43db-9b0d-28abe9442898); [2015](https://spiral.imperial.ac.uk/entities/publication/64d08916-d243-4f77-9add-5e2b3cc281b2)). However, similar reductions do not necessarily translate into similar financial outcomes. A household whose daily routine already falls in cheap hours can save without changing anything, while one whose routine falls in expensive hours may pay more despite its efforts.

This study uses only the trial's smart-meter and tariff data, and focuses on one link that earlier work leaves open: how a household's response during price events translates into what it actually pays. I separate each household's bill change into two parts. The **mechanical price-schedule effect** arises from when the household's usual consumption happens to fall, with no change in behavior. The **behavioural-response component** is the estimated effect of the household changing its consumption when prices change.

I hope to learn how strongly households respond to price events, how much of the tariff's financial effect is mechanical rather than behavioural, and how unevenly both parts are spread across households. Understanding this could help inform tariff designs that encourage demand shifting without disproportionately burdening households with limited flexibility.

## 2. Background and Related Work

**What is already established.** Earlier studies of this trial and similar tariffs have five main findings:

- **Households respond to prices, but modestly.** On average, households on the dynamic tariff used about 5% less electricity when prices were high and about 6% more when prices were low. The response was strongest between 9 am and 4 pm and close to zero at night ([Bañales et al., 2026](https://doi.org/10.1016/j.egyai.2026.100686)).
- **Households differ a lot from one another.** Many households did not change their use at all at certain times of day, and about 31% used *more* electricity when prices were high ([Bañales et al., 2026](https://doi.org/10.1016/j.egyai.2026.100686)). The households that paid most attention to the tariff cut back clearly when prices were high and used more when prices were low, while others barely reacted ([Schofield, 2015](https://spiral.imperial.ac.uk/entities/publication/4ad3c39f-8bf7-4a66-b832-5a189111e0fa)).
- **Socioeconomic group made little difference.** Richer and poorer neighbourhoods responded to price changes by similar amounts ([Schofield et al., 2015](https://spiral.imperial.ac.uk/entities/publication/64d08916-d243-4f77-9add-5e2b3cc281b2); [Bañales et al., 2026](https://doi.org/10.1016/j.egyai.2026.100686)).
- **Routine matters more than who you are.** Households with irregular, less predictable electricity use responded the most. Households with steady, predictable routines responded the least ([Bañales et al., 2026](https://doi.org/10.1016/j.egyai.2026.100686)).
- **Some households can save without changing anything.** Households that already use much of their electricity at cheaper times benefit from time-varying prices automatically ([O'Neill & Weeks, 2019](https://www.eprg.group.cam.ac.uk/eprg-working-paper-1906/)). Modelling for the UK regulator found that a slight majority of lower-income customers would pay less on such tariffs ([CEPA, 2017](https://www.ofgem.gov.uk/system/files/docs/2017/07/distributional_impact_of_time_of_use_tariffs_1.pdf)).

**What would not be novel.** Grouping households by baseload or evening consumption and comparing their response would largely repeat this work, so it is not a research question in this study.

**The gap this study addresses.** Earlier studies measured how much households changed their electricity use, or estimated bill changes by assuming a level of response, but none linked the response actually measured in this trial to what each household paid. This study makes that link by splitting each household's bill change into the part caused by the price schedule alone and the part caused by the household changing its behavior.

**How this shapes the study.** Because average response and differences between households are already well documented, this study asks only two questions: how households respond to price events, and what that response means for their bills. Because households chose to join the dynamic tariff, I do not compare the two groups directly; I compare each household with its own normal behavior and with flat-tariff households at the same moments, and I test my estimate of normal behavior on households that received no price signals.

## 3. Research Questions and Hypotheses

The study asks two questions. The first establishes the event-level response; the second, the main contribution, traces that response through to household bills.

**RQ1. When the price is High or Low, how much do households on the dynamic tariff change their electricity use?**

The change is measured against what the same household normally uses at that time of day at the Normal price. Flat-tariff households, observed at the same moments, are used to remove changes caused by weather or other shared conditions.

- *H1a (High prices):* Households use less electricity than normal during High-price periods. I expect a reduction of about 5%, the size found by Bañales et al. (2026).
- *H1b (Low prices):* Households use more electricity than normal during Low-price periods. I expect an increase of about 6%, the size found by Bañales et al. (2026).
- *H1c (Shifting):* Part of the High-price reduction is moved to other hours, not saved. I expect households to use more than normal in the hours just before and just after a High-price period.

**RQ2. Compared with the flat tariff, how much more or less does each household pay on the dynamic tariff, and why?**

Each household's bill change is split into two parts. The mechanical price-schedule effect is what the household would gain or lose without changing its electricity use at all. The behavioural-response component is the estimated extra gain or loss from changing its use when prices change.

- *H2a (Price schedule):* Most households pay less on the dynamic tariff, and most of the average saving comes from the price schedule itself, not from changed behavior. I expect this because the Normal dynamic rate (11.76p/kWh) is below the flat rate (14.228p/kWh) and applied in about 86% of hours ([Bañales et al., 2026](https://doi.org/10.1016/j.egyai.2026.100686)).
- *H2b (Behavior):* Savings from changed behavior are small on average and concentrated in a minority of households. For some households, changed behavior raises the bill, because they used more electricity when prices were high.
- *H2c (Who loses):* Some households pay more on the dynamic tariff even though they responded to prices, because their normal routine falls in High-price periods.

## 4. Data Selected for Analysis

**Dataset:** I will use the [SmartMeter Energy Consumption Data in London Households](https://data.london.gov.uk/dataset/smartmeter-energy-consumption-data-in-london-households-vqm0d), published by UK Power Networks through the London Datastore. It contains half-hourly electricity readings (kWh) for 5,566 London households from November 2011 to February 2014, about 167 million rows. Each row holds a household identifier, its tariff group (dynamic or standard), a timestamp and the reading. About 1,100 households were on the dynamic time-of-use tariff throughout 2013; the rest paid a flat 14.228p/kWh. A tariff file in the same release gives the 2013 schedule of High (67.20p/kWh), Normal (11.76p/kWh) and Low (3.99p/kWh) periods. No other data source is used.

**License:** The data are released under [Creative Commons Attribution 4.0 (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) and may be used and shared with attribution to UK Power Networks and the London Datastore.

**Suitability:** Half-hourly consumption and the price schedule are recorded together, so I can measure responses to price events and reconstruct each household's bill under both tariffs. The flat-tariff group, observed at exactly the same moments, provides a comparison for weather, daylight and holidays. Two features limit causal claims and shape the design: households chose to join the dynamic tariff, and events were scheduled according to grid and generation conditions rather than at random.

**Ethical considerations:**

- **Privacy:** half-hourly readings can reveal when people are home, asleep or away. Household IDs are pseudonymous; I will report only aggregates and never attempt to link households to other data.
- **Labels:** bill outcomes are described by consumption patterns, not income or social class. I will not treat any consumption pattern as a proxy for poverty, and will frame low response as constraint rather than unwillingness.
- **Selection:** dynamic-tariff households opted in, so results describe households willing to try such a tariff, in London in 2013, and may not transfer to a mandatory tariff or today's energy market.
- **Stakes:** findings about who gains and loses could inform real tariff design, so uncertainty and limitations will be reported prominently.

## 5. Methodology

The analysis moves from raw files to a cleaned panel, estimates the event-level response (RQ1), and then traces it through to household bills (RQ2). All code will run as one reproducible Python pipeline.

### 5.1 Data gathering

I will download the consumption files and the tariff schedule from the London Datastore and convert them to Parquet with DuckDB. This turns 10 GB of text into a compact table that can be queried quickly with SQL.

### 5.2 Data processing

I will keep readings from 2013, drop missing, duplicate and implausible values without imputing them, and keep households with readings for at least 90% of the year. Each half-hour is then joined to its price (High, Normal or Low), taking care that the two daylight-saving days line up correctly, and consecutive High or Low half-hours are grouped into events. To keep the models manageable, the analysis uses each event, the six hours before and after it, and the same clock hours on the four nearest event-free days of the same type (weekday or weekend). Readings are energy per half-hour (kWh); average power in kW is twice that value.

### 5.3 Exploratory analysis

I will plot the average daily load of both groups and a calendar of price events, and compare the two groups' consumption levels and patterns. This documents how households that chose the dynamic tariff differ from flat-tariff households before any modelling.

### 5.4 RQ1: Response to price events (difference-in-differences)

Households chose the dynamic tariff, so the two groups cannot be compared directly. I will instead use a difference-in-differences regression with household and time fixed effects, estimated by ordinary least squares. It compares the gap between the groups during price events with the gap between the same groups at comparable times without an event.

$$y_{it} = \alpha_{i,h(t),d(t)} + \lambda_t + \beta_H \, (D_i \times \mathrm{High}_t) + \beta_L \, (D_i \times \mathrm{Low}_t) + \varepsilon_{it}$$

Here y is a household's use in a half-hour (kWh), α captures each household's normal routine by hour and day type, λ captures conditions shared by everyone at that moment, such as weather, and D marks dynamic-tariff households. The coefficients β_H and β_L are the average change in use during High- and Low-price periods for households that chose the tariff. They do not measure the effect of joining the tariff, the effect on households that did not join, or total energy saved, since some use may move to other hours.

The estimate is causal only if, without a price signal, the gap between the groups would have been the same during events as at other times. This could fail because events were called on days of grid stress, so I will test it with fake events on high-demand days that had no real event. If the test fails, I will report associations, not causal effects.

An event study, which estimates the effect hour by hour from six hours before to six hours after each event, will show whether households shift use to other hours. Standard errors are clustered by household and by date, because all households share the same events. I will compare the results with the −4.6% (High) and +5.7% (Low) found by Bañales et al. (2026).

### 5.5 RQ2: Bill decomposition (main contribution)

For each dynamic-tariff household I will calculate three annual bills: (A) usual consumption at the flat price, (B) usual consumption at dynamic prices, and (C) actual consumption at dynamic prices. B − A is the mechanical price-schedule effect, and C − B is the behavioural-response component. All three bills cover exactly the same half-hours, so gaps in the data cannot appear as bill differences.

Usual consumption is what the household would have used without a price signal. I will predict it with a model (regularized linear regression or gradient-boosted trees) trained on the household's Normal-price periods, using time of day, day type, month and the flat-tariff group's average use at the same moment. The model is validated on whole held-out weeks. Two checks guard against bias: the same procedure applied to flat-tariff households should show no behavioural response, and the average response should agree with the RQ1 estimate.

The behavioural component is an estimate, not an observation. It cannot capture use shifted more than six hours from an event, or any effect of simply being on the tariff. I will therefore report the spread across households and group averages with bootstrap confidence intervals, not claims about single households. To describe who gains and loses, I will relate both components to each household's annual consumption and evening-peak share (4 pm to 8 pm), both calculated from usual consumption.

This method suits the question because it turns a statistical effect into money per household, and separates what the tariff does automatically from what it asks households to do.

### 5.6 Robustness checks

I will repeat the analysis with fake event dates, with each event left out in turn, in logs instead of kWh, and with different coverage thresholds (80% and 95%) and event windows (three hours). Results that hold across these choices do not depend on one event or one modelling decision.

### 5.7 Presentation

Three figures carry the results. An event-study plot shows use before, during and after events, which is the evidence for shifting. A distribution plot shows how the mechanical effect, the behavioural component and the total bill change are spread across households, because the spread, not the average, shows who gains and loses. A scatter plot of the behavioural component against the mechanical effect separates households that gain or lose through routine from those that gain or lose through response. All code and cleaning decisions will be in a public GitHub repository.

## 6. Unknowns and Dependencies

The deadline is December 8, so I will work in order: data processing, RQ1, then RQ2, and drop the optional robustness checks if time runs short. The main analytical risk is that households chose the tariff; if the placebo tests fail, I will report associations instead of causal effects. The behavioural component depends on how well I can predict usual consumption. If the check on flat-tariff households shows bias, I will simplify the model or limit the results to cases where predictions are accurate.

Two practical risks remain. The data are large (about 167 million readings), which I will handle with DuckDB and, if needed, a sample of households. Missing or faulty readings will be excluded under documented rules, and the coverage checks test whether this changes the results. Finally, per instructor feedback, the study uses only the electricity data, so it cannot say how results differ by income or class.

## References

1. UK Power Networks. (2014). *SmartMeter energy consumption data in London households* [Data set]. London Datastore. CC BY 4.0. [Link](https://data.london.gov.uk/dataset/smartmeter-energy-consumption-data-in-london-households-vqm0d)
2. Bañales, S., Dormido, R., & Duro, N. (2026). Explainable AI for predicting household demand flexibility: Insights from smart meter data and price-based programs. *Energy and AI, 24*, 100686. https://doi.org/10.1016/j.egyai.2026.100686
3. Cambridge Economic Policy Associates. (2017). *Distributional impact of time of use tariffs* (Report for Ofgem). [Link](https://www.ofgem.gov.uk/system/files/docs/2017/07/distributional_impact_of_time_of_use_tariffs_1.pdf)
4. O'Neill, E., & Weeks, M. (2019). *Causal tree estimation of heterogeneous household response to time-of-use electricity pricing schemes* (EPRG Working Paper 1906). University of Cambridge. [Link](https://www.eprg.group.cam.ac.uk/eprg-working-paper-1906/)
5. Schofield, J., Carmichael, R., Tindemans, S., Woolf, M., Bilton, M., & Strbac, G. (2014). *Residential consumer responsiveness to time-varying pricing* (Report A3, Low Carbon London LCNF project). Imperial College London. [Link](https://spiral.imperial.ac.uk/entities/publication/4322e7bf-0c73-43db-9b0d-28abe9442898)
6. Schofield, J., Carmichael, R., Tindemans, S., Woolf, M., Bilton, M., & Strbac, G. (2015). Experimental validation of residential consumer responsiveness to dynamic time-of-use pricing. *23rd International Conference on Electricity Distribution (CIRED)*. [Link](https://spiral.imperial.ac.uk/entities/publication/64d08916-d243-4f77-9add-5e2b3cc281b2)
7. Schofield, J. R. (2015). *Dynamic time-of-use electricity pricing for residential demand response: Design and analysis of the Low Carbon London smart-metering trial* [Doctoral thesis, Imperial College London]. [Link](https://spiral.imperial.ac.uk/entities/publication/4ad3c39f-8bf7-4a66-b832-5a189111e0fa)
8. Schofield, J. R., Tindemans, S. H., & Strbac, G. (2016). *A baseline-free method to identify responsive customers on dynamic time-of-use tariffs* [Preprint]. arXiv:1605.08078. [Link](https://arxiv.org/abs/1605.08078)
