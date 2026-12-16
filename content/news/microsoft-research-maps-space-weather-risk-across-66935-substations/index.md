---
lang: en
title: Microsoft Research maps space-weather risk across 66,935 substations
teaser: 'Microsoft Research built a machine-learning system to estimate how geomagnetic storms could affect 66,935 substations across the continental United States. It combines solar-wind observations and forecasts of geomagnetic activity with local geology and grid data to estimate risk 30–60 minutes ahead. The aim is more specific than warning that a storm is coming: operators could see where its effects may be strongest. But the system has not been tested as part of live grid operations.'
published_at: '2026-09-30T16:14:53.574216+00:00'
listed_at: '2026-09-30T16:15:10.547559+00:00'
category: ai
score: 0.9
source: https://www.microsoft.com/en-us/research/blog/forecasting-space-weather-risks-on-power-grids/
author: neuronium
translation: /news/prognoz-riskov-kosmicheskoi-pogody-dlia-elektrosetei/
---

## From solar wind to local risk

Space-weather forecasting links several systems whose effects vary across time and place. The solar wind changes quickly; its interaction with Earth’s magnetosphere is irregular; and local geology and grid characteristics shape what happens at the surface. Poorly conducting bedrock can amplify geomagnetically induced currents, while latitude and transmission-line orientation also affect the impact on individual sites.

The pipeline has three stages:

```cards numbered
1. It uses solar-wind measurements from the L1 Lagrange point to forecast the AE and Dst indices, while collecting location and geological conductivity data for each substation.
2. A gradient-boosting model combines those forecasts with local data to estimate dB/dt, the rate of change in the magnetic field associated with GIC risk.
3. It converts those estimates into local risk levels and combines them into a map of the continental United States.
```

```figure
src: fig_0.jpg
caption: "Figure 1. End-to-end forecasting pipeline from L1 solar-wind measurements to location-specific risk estimates across 66,935 U.S. substations."
source: "Source: [microsoft.com](https://www.microsoft.com/en-us/research/blog/forecasting-space-weather-risks-on-power-grids/)"
```

Fifty AI agents helped develop features, validation methods and model settings across the pipeline. The project used open data sources, including NASA OMNI, Kyoto World Data Center data aggregated by NASA, magnetometer observations from INTERMAGNET and the U.S. Geological Survey, and grid data obtained from GridSFM.

## What the evaluation shows

The AE model was built to forecast rare but intense geomagnetic activity that can threaten infrastructure. From 2020 to 2026, it produced forecasts across nearly the full observed AE range and outperformed several empirical methods based on solar-wind data.

The Dst model added a broader measure of storm intensity. During the most active geomagnetic periods from 2020 to 2026, it outperformed the Burton equation in 62.2% of individual hours. Combined with AE forecasts, it improved detection of strong events in the full pipeline by 1.2 percentage points.

For the GIC-risk stage, the researchers compared the model with simple linear regression; they say there is no widely used operational system for a direct industry comparison. The system detected:

```cards
- 76.5% of large events (≥10 nT/min)
- 81.2% of strong events (≥20 nT/min)
- 64.1% of extreme events (≥50 nT/min)
```

False alarms increased as storm intensity rose, reflecting a trade-off between missed events and more cautious warnings. Detection was strongest at northern stations, where geomagnetic activity is more intense.

```figure
src: fig_1.jpg
caption: "Figure 2. Detection rates across storm-severity thresholds for regionally different substations, with a comparison between the average POD for each severity tier."
source: "Source: [microsoft.com](https://www.microsoft.com/en-us/research/blog/forecasting-space-weather-risks-on-power-grids/)"
```

## A map, not a grid-control system

The final stage turns geomagnetic forecasts into local dB/dt estimates, accounting for storm conditions, each substation’s latitude and local geology. Rather than issue one alert for the entire continental United States, the system creates a continuous map that distinguishes lower-risk areas from places where poorly conducting geology could intensify surface effects.

```figure
src: fig_2.jpg
caption: "Figure 3. Demonstration of a continental GIC risk assessment under a representative major-storm scenario. Colors indicate modeled risk levels across 66,935 substations."
source: "Source: [microsoft.com](https://www.microsoft.com/en-us/research/blog/forecasting-space-weather-risks-on-power-grids/)"
```

The illustrated major storm is a continent-wide simulation, not a record of an event on an operating power grid. The map could help identify locations for closer analysis, but it does not establish how utilities would act on the estimates. In an inference measurement, the current pipeline calculated scores for all 66,935 substations in about 333 milliseconds.

```facts cols=3
66,935 | substations
30–60 minutes | lead time
333 milliseconds | calculation
```

I think the most meaningful result is the shift from a general storm warning to a location-specific estimate. The limits matter just as much: the GIC model is benchmarked against a simple regression, and the project says further validation with utilities and operational data is needed before the system can be used in grid management. The announcement does not say how its alerts would fit into existing engineering reviews or how often false alarms would be acceptable.

The work sits alongside other Microsoft research on AI for power grids. An open grid-data pipeline provided realistic models of U.S. transmission networks, while GridSFM applies deep learning to AC optimal power flow for faster scenario analysis. The researchers’ next steps include extending the forecast horizon beyond 30–60 minutes, adapting the system to other regions, connecting forecasts to existing utility decisions and assessing risk for individual transformers.

That is the gap between a fast map and an operational tool: local forecasts may help utilities prioritize inspections and consider measures such as adjusting reactive-power reserves or temporarily reconfiguring parts of the grid, but the project has not yet shown how those estimates perform inside utility workflows.

```video outside
embed: "https://www.youtube-nocookie.com/embed/MCB3zM5dEVI"
title: video
source: "Source: [microsoft.com](https://www.microsoft.com/en-us/research/blog/forecasting-space-weather-risks-on-power-grids/)"
```
