---
lang: en
title: Google opens its SynthID checker for images, video and audio
teaser: Google has opened its SynthID checker to everyone, giving people a single place to test images, video and audio for watermarks added by AI tools. The format support is broad, but the more consequential question is whether a watermark system can work across competing companies’ models—and whether a positive or negative result tells users enough to trust what they see.
published_at: '2026-10-07T14:12:30.426306+00:00'
listed_at: '2026-10-07T14:12:48.866138+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/10/07/googles-new-synthid-website-can-identify-ai-generated-media/
author: neuronium
translation: /news/novyi-sait-google-raspoznaet-sozdannye-ii-izobrazheniia-video-i-audio-s-pomoshch/
---

## What the checker covers

The site accepts images in JPG, JPEG, PNG, BMP, WEBP, AVIF, HEIC, HEIF, TIFF, TIF and GIF; video in MP4, MOV and WEBM; and audio in WAV, MP3, OGG, FLAC, AAC and M4A.

```chips
images | video | audio
```

```figure
src: fig_0.jpg
caption: "Image Credits: Google Image Credits: Google"
source: "Source: [techcrunch.com](https://techcrunch.com/2026/10/07/googles-new-synthid-website-can-identify-ai-generated-media/)"
```

SynthID is Google’s watermarking technology, introduced in 2023. Google says its models Nano Banana, Veo and Lyria use it, along with generation features in Gemini, Flow, ProducerAI and Vids. These tools add a SynthID watermark to the material they create.

SynthID is also supported by OpenAI, NVIDIA and Kakao. OpenAI has its own site for checking content, while Apple is reported to be preparing support for the technology.

The checker’s reach is not limited to a new website. SynthID verification is already built into the Gemini app and Google Chrome. Google says people submit about one million content-check requests each day.

## The limit of a watermark

Microsoft and Meta have their own standards for labeling and checking content. But those tools do not always identify material reliably, and often fail to recognize content made by models from the companies that developed them.

I think that is the real test for SynthID: not how many file formats a public checker accepts, but how consistently it works across the tools people actually use. Support from several companies is a useful start, yet a watermark can only help when creators apply it and verification tools can detect it.

Google’s million daily requests suggest strong demand for a way to check suspicious media. What the announcement does not establish is how often the checker returns a clear answer—or what users should conclude when it finds no SynthID watermark.
