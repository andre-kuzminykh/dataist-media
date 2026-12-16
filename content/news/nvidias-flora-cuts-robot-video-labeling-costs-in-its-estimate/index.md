---
lang: en
title: Nvidia’s Flora cuts robot-video labeling costs in its estimate
teaser: 'Nvidia has released Flora, an open set of models for labeling robot-training videos across three tasks: describing actions and when they happen, scoring progress for trial-and-error learning, and flagging successful outcomes after deployment. The company says Flora is already used to train GR00T and can process up to 200,000 hours of video a day on 512 GB300 GPUs. Nvidia’s cost estimate puts an hour of labeling at about 72 cents, versus about $88.50 for GPT-6 Astra. The release matters because robot training needs more than video: it needs labels detailed enough to turn footage into data models can learn from.'
published_at: '2026-10-25T11:11:06.664455+00:00'
listed_at: '2026-10-25T11:11:21.935895+00:00'
category: robotics
score: 0.9
source: https://the-decoder.com/nvidia-open-sources-flora-to-make-robot-video-labeling-125x-cheaper-than-gpt-6-astra/
author: neuronium
translation: /news/nvidia-otkryla-kod-flora-razmetka-video-dlia-robotov-obkhoditsia-v-125-raz-deshe/
---

## Three models, three labeling jobs

Flora is built from three Qwen3.5 models fine-tuned for different tasks:

```cards
- The 9-billion-parameter model divides video into action segments.
- One 27-billion-parameter model describes each action in context, using what happened before and after it.
- Flora-Rewarder, also with 27 billion parameters, can score an episode from 1 to 5, classify each half-second step as normal, suboptimal or failed, and rate performance against criteria supplied in the prompt.
```

That combination is the point: most existing tools support only one type of label, while large language models can produce several but may be too expensive to apply across large video collections. Nvidia says Flora is available on Hugging Face.

The performance picture is mixed. On a test of 50 videos, Nvidia says Flora scored slightly better than GPT-6 Astra, even though Astra had access to all its reasoning capabilities. Claude Opus 5 did substantially worse in the same test. The cost figures, however, are forecasts based on an assumed GPU rental price of $10 per hour, not measurements from production use.

```compare
Flora | $0.72 per hour
GPT-6 Astra | $88.50 per hour
```

## Stronger at timing than description

On the public WGO-Bench, Flora is better at finding action boundaries, but trails Astra on the overall score and Gemini 3.8 Flash on description accuracy. The researchers say Flora’s advantage comes mainly from locating actions precisely in time.

Nvidia’s own DenseCaptionBench gives Flora the lead across all metrics on videos of people. On robot videos, it ranks second to Astra. The researchers also point out a limitation in the method: GPT-6 Astra evaluates descriptions despite being one of the models under evaluation.

```figure
src: fig_0.jpg
caption: "Flora breaks videos down into time segments, describes each action, and evaluates the execution and outcome of an episode. | Image: Nvidia"
source: "Source: [the-decoder.com](https://the-decoder.com/nvidia-open-sources-flora-to-make-robot-video-labeling-125x-cheaper-than-gpt-6-astra/)"
```

For judging failures inside an episode, Flora has a clearer edge. On RoboRewardBench, its error rate is 27.8% lower than Astra’s. The paper attributes the difference to partially completed tasks: when a robot tips a bottle but does not knock it off the table, Flora gives it 3 out of 5, matching the human rating, while Astra gives it 1.

Flora-Rewarder identifies 53.3% of failed steps within episodes. No competitor exceeds 11.7%, and Astra identifies none. The trade-off is that Flora incorrectly marks about 11% of normal steps as errors. Astra leads instead on criterion-based evaluation and trajectory ranking.

```figure
src: fig_1.jpg
caption: "A segmentation model and a captioning model produce timestamped descriptions, while a single reward model generates all three types of ratings. | Image: Nvidia"
source: "Source: [the-decoder.com](https://the-decoder.com/nvidia-open-sources-flora-to-make-robot-video-labeling-125x-cheaper-than-gpt-6-astra/)"
```

In videos with many short hand movements, Flora identifies 34 of 37 individual actions; Astra finds only four. But Flora can split a long action into too many small steps and describe it incorrectly. In one clip, a robot hand wipes a plate with a cloth, and Flora calls it folding a napkin.

```figure
src: fig_2.jpg
caption: "Flora hits 57.1 percent annotation quality at $0.72 per video hour according to Nvidia, while GPT-6 Astra reaches 53.7 percent at $88.49. | Image: Nvidia"
source: "Source: [the-decoder.com](https://the-decoder.com/nvidia-open-sources-flora-to-make-robot-video-labeling-125x-cheaper-than-gpt-6-astra/)"
```

## The strategic value is in the data pipeline

Nvidia presents Flora as an open alternative to commercial services such as Scale AI’s Physical AI Data Engine. Researchers can use it to scale their own robotics datasets and test approaches such as transferring human demonstrations to robots.

The release also extends work Nvidia has already shown on reducing the data bottleneck. At GTC earlier this year, the company demonstrated a data pipeline that automatically prepares, multiplies and evaluates training material. Flora adds detailed labels and reward signals extracted from video. It fits Nvidia’s broader push across robotics hardware, training data, simulation and AI models; Google’s recently announced Gemini 4 Argon targets a similar part of the training process by identifying stages in training videos and marking failed actions.

```figure
src: fig_3.jpg
caption: "Flora leads on human recordings, outcome scoring, and step-by-step ratings, while GPT-6 Astra wins on WGO-Bench, robot videos, and rubric scoring. | Image: Nvidia"
source: "Source: [the-decoder.com](https://the-decoder.com/nvidia-open-sources-flora-to-make-robot-video-labeling-125x-cheaper-than-gpt-6-astra/)"
```

```figure
src: fig_4.jpg
caption: "In one example episode, Flora identifies 34 of 37 reference actions, while GPT-6 Astra catches only four. | Image: Nvidia"
source: "Source: [the-decoder.com](https://the-decoder.com/nvidia-open-sources-flora-to-make-robot-video-labeling-125x-cheaper-than-gpt-6-astra/)"
```

I think the price comparison is the headline, but not yet the strongest evidence. The estimates depend on Nvidia’s assumed rental cost, and the results vary by task: Flora is unusually good at finding failures and action boundaries, but Astra still leads in some evaluations. What I’d want to know is how often those false alarms and over-segmented actions force people to correct the labels. If that work is substantial, the cheap pass through video may be only one part of the cost—and the more consequential test of Flora will be whether open tooling makes Nvidia’s training pipeline easier to adopt.

```video outside
src: "https://dataist.ai/news/nvidia-otkryla-kod-flora-razmetka-video-dlia-robotov-obkhoditsia-v-125-raz-deshe/vid_0.mp4"
poster: "https://the-decoder.de/wp-content/uploads/2026/10/nvidia-flora-hero-title-1.jpg"
source: "Source: [the-decoder.com](https://the-decoder.com/nvidia-open-sources-flora-to-make-robot-video-labeling-125x-cheaper-than-gpt-6-astra/)"
```
