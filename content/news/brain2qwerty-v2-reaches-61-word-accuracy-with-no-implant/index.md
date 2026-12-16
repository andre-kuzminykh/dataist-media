---
lang: en
title: Brain2Qwerty v2 reaches 61% word accuracy with no implant
teaser: A brain-to-text decoder that requires no surgery has reached 61% word accuracy on sentences read out of magnetoencephalography recordings, against 8% for other non-invasive methods. Brain2Qwerty v2 is an end-to-end pipeline that decodes sentences in real time, and its authors say it is approaching the accuracy of decoders that need an implant. The team is releasing the full training code for both v1, presented last year, and v2. Its partner, the Basque Center on Cognition, Brain, and Language, is publishing the v1 dataset.
description: A brain-to-text decoder that requires no surgery has reached 61% word accuracy on sentences read out of magnetoencephalography recordings, against 8% for other non-invasive methods. Brain2Qwerty v2 is an end-to-end pipeline that decodes sentences in real time, and its authors say it is approaching the accuracy of decoders that need an implant. The team is releasing the full training code for…
published_at: '2026-08-31T01:46:12.592829+00:00'
cover: /news/ot-mozgovykh-voln-k-slovam-brain2qwerty-novyi-put-k-obshcheniiu-bez-operatsii/cover.jpg
author: neuronium_gh
translation: /news/ot-mozgovykh-voln-k-slovam-brain2qwerty-novyi-put-k-obshcheniiu-bez-operatsii/
hub:
- - https://dataist.ai/topic/code
  - AI for coding
- - https://dataist.ai/papers
  - Covered papers
- - https://dataist.ai/glossary
  - Glossary
---

A brain-to-text decoder that requires no surgery has reached 61% word accuracy on sentences read out of magnetoencephalography recordings, against 8% for other non-invasive methods. Brain2Qwerty v2 is an end-to-end pipeline that decodes sentences in real time, and its authors say it is approaching the accuracy of decoders that need an implant. The team is releasing the full training code for both v1, presented last year, and v2. Its partner, the Basque Center on Cognition, Brain, and Language, is publishing the v1 dataset.

```figure outside
src: "https://dataist.ai/news/ot-mozgovykh-voln-k-slovam-brain2qwerty-novyi-put-k-obshcheniiu-bez-operatsii/fig_0.mp4"
source: "Source: [ai.meta.com](https://ai.meta.com/blog/brain2qwerty-brain-ai-human-communication/)"
```

The clinical target is people with brain damage who have lost the ability to speak or write. That case has already been made with surgery: stereotactic electroencephalography and electrocorticography have shown that a neuroprosthesis feeding signals to an AI decoding system can restore communication. What they have not shown is how to scale, since every user needs an operation. The non-invasive route exists to close that distance, and until now it has been far behind — 8% word accuracy is not a communication device, it is a demonstration.

```figure outside
src: "https://dataist.ai/news/ot-mozgovykh-voln-k-slovam-brain2qwerty-novyi-put-k-obshcheniiu-bez-operatsii/fig_1.jpg"
source: "Source: [ai.meta.com](https://ai.meta.com/blog/brain2qwerty-brain-ai-human-communication/)"
```

Brain2Qwerty v2 was trained on about 22,000 sentences from nine volunteers. Each spent ten hours inside a magnetoencephalography machine, actively typing.

Rather than hand-designed pipelines that hunt for individual neural events, the team used end-to-end deep learning that decodes directly from the raw brain signals. Large language models fine-tuned on neural data supply semantic context, which is what lets the system tie noisy recordings to language that stays coherent across a sentence.

```figure outside
src: "https://dataist.ai/news/ot-mozgovykh-voln-k-slovam-brain2qwerty-novyi-put-k-obshcheniiu-bez-operatsii/fig_2.jpg"
source: "Source: [ai.meta.com](https://ai.meta.com/blog/brain2qwerty-brain-ai-human-communication/)"
```

AI agents were used to search for optimizations to the decoding pipeline, but the engineers chose the final training configuration by hand. That division of labor is stated plainly and is worth keeping in mind whenever a lab says agents helped: here they searched, humans decided.

The result is connected sentences recovered from noisy neural signals. Word accuracy came in at 61%, and for the best participant it reached 78%, with more than half of all sentences decoded with one word error or none.

```figure outside
src: "https://dataist.ai/news/ot-mozgovykh-voln-k-slovam-brain2qwerty-novyi-put-k-obshcheniiu-bez-operatsii/fig_3.jpg"
source: "Source: [ai.meta.com](https://ai.meta.com/blog/brain2qwerty-brain-ai-human-communication/)"
```

The authors also found that decoding accuracy rises logarithmically with the amount of data, which they read as evidence that the remaining gap to surgical methods can be closed by collecting more.

The work sits inside a broader program to build open foundation models of the brain, alongside Tribev2 for encoding perception, NeuralSet for processing brain data at scale, and NeuralBench for evaluating models systematically. Through the Digital Brain Project initiative, the team recently set up a $5 million fund to support open datasets, on the argument that neurological disease will be identified, diagnosed and treated faster through open work than through labs operating alone.

```video outside
src: "https://video-bru2-1.xx.fbcdn.net/o1/v/t2/f2/m69/AQMFBDob3P46pJNLYmzETyt0b-vf34GSI9Xgb121nGNATas5I58coH9_U6DszbgZ0A9xQhbyictKBBByrbzGWudV.mp4?strext=1&_nc_cat=107&_nc_sid=8bf8fe&_nc_ht=video-bru2-1.xx.fbcdn.net&_nc_ohc=4g0ZR0aEG6QQ7kNvwFnkrKt&efg=eyJ2ZW5jb2RlX3RhZyI6Inhwdl9wcm9ncmVzc2l2ZS5GQUNFQk9PSy4uQzMuMTI4MC5hc2ljX2hxMl9oZF9wcm9ncmVzc2l2ZSIsInhwdl9hc3NldF9pZCI6MTU3MzU2NjIxMDk2NzMzMywiYXNzZXRfYWdlX2RheXMiOjY1LCJ2aV91c2VjYXNlX2lkIjoxMDYyNiwiZHVyYXRpb25fcyI6MTAsInVybGdlbl9zb3VyY2UiOiJ3d3cifQ%3D%3D&ccb=17-1&_nc_gid=CT1_MeL5unqe5FbiOe3IgQ&_nc_ss=7820f&_nc_zt=28&oh=00_AQJcpI1wzCPtYwkBPjCVF5hOAtAGteFkUw-GK-hJu2O3uA&oe=6A9ACA43&bitrate=3977235&tag=asic_hq2_hd_progressive"
poster: "https://scontent-bru2-1.xx.fbcdn.net/v/t15.5256-10/732068558_4374549919484016_2087299503952942598_n.jpg?_nc_cat=107&ccb=1-7&_nc_sid=b07905&_nc_ohc=phXG5g-GcmgQ7kNvwHmK19O&_nc_oc=Adr4rmjt8unj-3fv_mAJW3kDHB7JavWym1-8fMA96sUh1oeFnFkQ_w3G_PEI8uRK72g&_nc_zt=23&_nc_ht=scontent-bru2-1.xx&_nc_gid=CT1_MeL5unqe5FbiOe3IgQ&_nc_ss=7820f&oh=00_AQJv2hnoVO1WDtoGAUSLa22xjanKpUawetGEFhGcr4XHGw&oe=6A9ABE7B"
source: "Source: [ai.meta.com](https://ai.meta.com/blog/brain2qwerty-brain-ai-human-communication/)"
```

The number I would watch is not 61% but the seventeen points between it and 78%. An average over nine people is a research result; a communication prosthesis has to work for the one person sitting in front of it. If the best participant is that far above the mean, then the variable that decides whether this helps someone is not the model but the individual brain, and nothing in the release says why one participant decoded so much better than the rest.

The release itself is also asymmetric in a way that is easy to skip past. Training code goes out for both versions; the dataset that goes with it is v1's, from the partner institution. The 22,000 sentences behind the 61% figure are not part of the announcement. For a project whose stated theory is that open data accelerates the field, and which has just funded open datasets to the tune of $5 million, the newest corpus staying in-house is the gap between the argument and the shipment.

And a logarithmic curve is a promise and an invoice at the same time. Reading it the authors' way, the remaining distance to implant-level accuracy is purchasable — but each further point costs a multiple of the data that bought the last one, and that data comes ten hours at a time, one volunteer at a time, in an MEG machine.
