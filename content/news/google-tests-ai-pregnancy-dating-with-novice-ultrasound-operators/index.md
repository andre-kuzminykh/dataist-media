---
lang: en
title: Google tests AI pregnancy dating with novice ultrasound operators
teaser: A prospective study tested whether AI could estimate pregnancy stage from “blind” ultrasound scans taken by health workers without sonography training. The model was evaluated at clinics in Chicago and Nairobi using a portable scanner, including at a site whose patient data had not been used to adapt it. Its average error was 4.18 days, compared with 4.48 days for expert sonographers—a result that matters because routine ultrasound remains out of reach for many pregnant women.
published_at: '2026-10-21T17:12:27.945176+00:00'
listed_at: '2026-10-21T17:12:48.877487+00:00'
category: ai
score: 0.9
source: https://research.google/blog/empowering-frontline-maternal-care-with-ai-assisted-ultrasound/
author: neuronium
translation: /news/ii-pomogaet-medikam-bez-spetsialnoi-podgotovki-provodit-uzi-dlia-nabliudeniia-za/
---

## A test beyond the training set

The approach uses a low-cost portable probe swept across the abdomen in a standard pattern. Instead of asking a novice operator to locate fetal anatomy and take precise measurements, the AI estimates gestational age from the resulting scan.

The prospective study, published in *JAMA Network Open*, moved beyond testing on new patients from the retrospective cohort used to train the original model. Researchers assessed it in working clinics, with novice operators and Clarius C3 portable scanners—equipment unfamiliar to the model.

The system had been trained on ultrasound data from 1,968 participants in North Carolina and Zambia, collected using Sonosite, GE and Butterfly Networks probes. Researchers then fine-tuned it using a pilot set of 120 participants in Chicago, about 6% of the original training set. That step adapted the model to the new equipment and extended its estimates beyond 36 weeks.

The prospective evaluation included 192 participants in Chicago and 193 in Nairobi. Nairobi data were not used for fine-tuning, making that clinic an independent external test.

```cards
- **Northwestern Medicine:** an academic medical center serving an urban population in Chicago, Illinois.
- **Jacaranda Health:** a network of urban community clinics in Nairobi, Kenya.
```

The clinics differed in when patients first sought prenatal care, how many routine scans they received and how gestational age was usually determined. The study also included multiple pregnancies, which can make tracking and measurement harder for both human operators and automated systems.

```compare
AI model | 4.18 days
Expert sonographers | 4.48 days
```

## What the error rate does—and does not—show

Across the 385 participants in the main analysis, between 16 and 36 weeks of pregnancy, the model’s mean absolute error was 4.18 days. That met the study’s criterion for non-inferiority to the clinical standard: expert sonographers’ measurements and formulas produced an error of 4.48 days.

Performance was similar across the two sites. The fine-tuned model’s error was 4.10 days in Chicago and 4.27 days in Nairobi, where it had not been adapted using local data. In the researchers’ analyses, it also outperformed conventional biometric formulas at estimated fetal weights above the 90th percentile.

The comparison is useful, but it is not a comparison with no care. The clinical standard requires an expert to find specific fetal views and take precise biometric measurements; the proposed system instead aims to make a different kind of scan useful when that expertise is unavailable. The study shows that the AI can estimate gestational age from those scans under the tested conditions. It does not establish how much the approach will improve access or outcomes in routine use.

```figure
src: fig_0.jpg
source: "Source: [research.google](https://research.google/blog/empowering-frontline-maternal-care-with-ai-assisted-ultrasound/)"
```

## Deployment is part of the test

The researchers also observed how the system fit into everyday clinic workflows. For consecutive examinations, spare batteries proved more practical than docking stations that required the device to be plugged in for charging. They point to clinician and patient trust as another implementation challenge, and suggest that confidence estimates could help the system reject low-quality scans and show clinicians how reliable a result is.

I think the more consequential question is what happens after a promising accuracy result: whether minimally trained workers can produce scans that the model can use reliably, and whether clinics can act on its estimates. The study’s two-site design is a meaningful step toward testing that, especially with Nairobi kept outside the fine-tuning process. But an error rate near the expert benchmark is evidence about estimation, not yet evidence that the service can be delivered widely.

Google’s work in clinics is part of its broader effort to expand access to healthcare, and the authors say they hope further research will help improve clinical care and availability. The case for this approach rests on a specific possibility: shifting some of the expertise needed for prenatal screening from the person holding the probe into the system interpreting the scan. Until that shift works reliably in routine care, the gap between a successful test and accessible care remains the hard part.

```video outside
src: "https://dataist.ai/news/ii-pomogaet-medikam-bez-spetsialnoi-podgotovki-provodit-uzi-dlia-nabliudeniia-za/vid_0.mp4#t=0.1"
source: "Source: [research.google](https://research.google/blog/empowering-frontline-maternal-care-with-ai-assisted-ultrasound/)"
```
