---
lang: en
title: Amateur astronomers find possible exoplanet signals in NASA data
teaser: Amateur astronomers used OpenAI Codex and open NASA data to search for possible exoplanets in observations from space telescopes. Kevin Bond checked light curves from about 100,000 stars observed by the Kepler mission and found two signals that a SETI researcher independently confirmed. It has not yet been established whether planets caused them. Ethan Bird applied the GPT-6.2 Astra model to data on about 19 million stars and selected 49 candidates; one was sent to TESS mission researchers for further review.
published_at: '2026-11-29T10:07:41.558154+00:00'
listed_at: '2026-11-29T10:07:54.102417+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/amateur-astronomers-use-openai-codex-to-spot-possible-new-exoplanets-in-old-nasa-data/
translation: /news/astronomy-liubiteli-s-pomoshchiu-openai-codex-ishchut-vozmozhnye-ekzoplanety-v-s/
---

Astronomers searched for transits: moments when a planet passes in front of its star from Earth’s perspective, blocking a small portion of its light. On a light curve, this appears as a dip in brightness. If the dip repeats at regular intervals, a planet could be the cause.

## Kevin Bond’s search through Kepler data

OpenAI engineer and amateur astrophotographer Kevin Bond asked Codex to compare published planet-search methods, combine them into one program, and test whether code changes improved the results. One AI agent processed light curves from about 100,000 stars observed by the Kepler mission from 2009 to 2018. A second agent examined more closely the candidates flagged by the first program. The system produced more than 200 signals in total, including 10 from previously confirmed planets.

Two stars stood out:

```cards
- **KIC 5689121** is in the constellation Lyra. It is cooler than the Sun and about half its size. The star’s brightness dips every 13.8 days; a possible planet is about 2.4 times wider than Earth.
- **KIC 6691030** is in the northern sky. Its brightness dips every 4.8 days, which could correspond to a planet smaller than Neptune.
```

A SETI Institute astronomer independently detected both signals. Vishal Gajjar, who oversees the institute’s international SETI programs, believes Bond’s pipeline may have identified candidates that conventional search methods missed. Initial checks look promising, but only follow-up observations can determine what caused the signals. According to OpenAI, that could take months or years.

## GPT-6.2 Astra selects 49 candidates

Ethan Bird, founder of the email startup Primitive, asked GPT-6.2 Astra to develop two searches: a broad search for planet candidates and a separate search in the habitable zone. The term refers to the range of distances from a star at which a planet with a suitable atmosphere could retain liquid water. The model studied scientific publications, wrote software, and ran initial checks.

The analysis used data on about 19 million stars from NASA’s TESS satellite, launched in 2018, as well as other open archives. The first run identified 49 candidates. Bird sent one of the most promising objects to TESS mission researchers, who plan to study it in more detail. He plans to send them two more candidates; the search is ongoing.

## What can mimic a planetary signal

A dip in brightness alone does not prove that a planet is near the star. A similar signal can occur when two stars eclipse each other. In addition, temperature fluctuations aboard a telescope can affect its instruments and make a star appear dimmer. Astronomers therefore assess candidates statistically or check them by other means. For example, the radial velocity method measures how strongly a planet’s gravity makes its star move back and forth.

AI has been used to search for planets for several years. In 2017, researchers trained a neural network on 15,000 verified Kepler signals and discovered an eighth planet orbiting the star Kepler-90. More than 6,400 exoplanets have been confirmed to date.

The SETI Institute and the Breakthrough Listen project use AI agents to work with the Allen Telescope Array in Northern California, and also use AI models to analyze incoming radio signals. NASA and IBM released a foundation model for lunar research. It uses 17 years of data collected by the Lunar Reconnaissance Orbiter and searches for water ice near the poles.

OpenAI introduced GPT-6.2 Astra in mid-November and calls it “the world’s best model for scientists.” Recently, the model independently produced a mathematical proof that can be checked using machine methods.

Dataist’s take: AI can help sift through observational archives faster and find signals for further review. But neither the two signals in the Kepler data nor the candidates selected by GPT-6.2 Astra confirm the existence of new planets yet; that will require additional observations.
