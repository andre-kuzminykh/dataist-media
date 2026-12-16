---
lang: en
title: Molmo 3 brings open 3D spatial understanding to compact models
teaser: Molmo 3 brings open 3D spatial understanding to compact vision models
published_at: '2026-12-12T13:11:41.969149+00:00'
listed_at: '2026-12-12T13:11:55.875918+00:00'
category: ai
score: 0.9
source: https://the-decoder.com/molmo-3-brings-open-source-3d-spatial-understanding-to-compact-vision-models/
translation: /news/molmo-3-dobavliaet-kompaktnym-modeliam-dlia-raboty-s-izobrazheniiami-otkrytoe-po/
---

The Allen Institute for AI has released Molmo 3, an open model for analyzing spatial relationships in images. Versions with 4 and 8 billion parameters are available, and the institute has published the code, weights, and training data. In tests, Molmo 3 estimated distances to points in images more accurately than Gemini 4 Argon, while its DoPoints feature displays instructions directly on photos using dots and arrows. The model also improved robotic-arm control, particularly on complex tasks and when moving objects.

## Molmo 3 brings spatial understanding to compact open models

## What Molmo 3 can do

Modern vision models can usually recognize objects in photos, but may struggle to estimate an object’s distance, determine a surface’s orientation, or locate the same point from different camera angles. Molmo 3 estimates distances in meters, determines surface orientations, matches points across views, and recognizes when a point is hidden in one of the images.

When prompted, the model can mark an object with a dot, outline it, or draw a 3D bounding box around it. Molmo 3 generates outlines without a separate model such as Meta’s SAM. Ai2 released versions with 4 and 8 billion parameters and made the training data available alongside the code and weights—a broader release than the open weights many labs typically publish.

## How DoPoints instructions work

DoPoints can show people how to use a device by marking up a photo. For example, if given a photo of a water distiller and asked to explain the steps, Molmo 3 will mark the relevant parts in sequence, such as a handle or start button. An arrow or icon indicates whether to hold, slide, press, or pull the component.

To prepare the training data, language models generated instructions, and 552 people marked the corresponding locations and movements in images.

```figure
src: fig_0.jpg
caption: "For each step in a task, DoPoints marks where to act and which way to move.  | Image: Ai2"
source: "Source: [the-decoder.com](https://the-decoder.com/molmo-3-brings-open-source-3d-spatial-understanding-to-compact-vision-models/)"
```

## Results on spatial tasks

According to Ai2’s technical report, Molmo 3 estimates the distance to individual points in an image close to the true value 83% of the time. For Gemini 4 Argon, the figure is 62%. Molmo 3’s advantage is particularly clear when matching a point across several images and estimating its distance: GPT-6 Astra performs significantly worse on this task.

On Ai2’s own benchmark, Molmo 3 slightly outperforms the specialized Metric3D v2 model at determining surface orientation. On established benchmarks, including NYUv2, however, specialized models remain ahead.

```figure
src: fig_1.jpg
caption: "When estimating distances to individual points in an image, Molmo 3 comes in well ahead of large API models and the specialized model MoGe-2. | Image: Ai2"
source: "Source: [the-decoder.com](https://the-decoder.com/molmo-3-brings-open-source-3d-spatial-understanding-to-compact-vision-models/)"
```

Gemini 4 Argon still marks and crops objects from images better than Molmo 3. Molmo 3 handles questions about spatial relationships better than other open models, although several commercial models score higher. Even the 4-billion-parameter version outperforms the much larger Qwen3.8-27B on these questions.

According to Ai2, Molmo 3 retains the general capabilities of its predecessor, Molmo 2, but performs slightly worse on long videos.

```figure
src: fig_2.jpg
caption: "Gemini 4 Argon and SAM 3 still outperform Molmo 3 at cutting objects out of images.  | Image: Ai2"
source: "Source: [the-decoder.com](https://the-decoder.com/molmo-3-brings-open-source-3d-spatial-understanding-to-compact-vision-models/)"
```

## Molmo 3 for robot control

Ai2 tested Molmo 3 as the foundation for a robot controller. On simple simulated tasks, the model performs at around the same level as similarly sized Qwen models. On more difficult tasks that require a better understanding of spatial relationships, robots controlled by Molmo 3 succeed noticeably more often.

In tests with a physical robotic arm, the MolmoBot version based on Molmo 3 grasped and moved objects more reliably than the original model.

```figure
src: fig_3.jpg
caption: "A robot controller built on Molmo 3 completes difficult tasks much more often than controllers built on similarly sized Qwen models.  | Image: Ai2"
source: "Source: [the-decoder.com](https://the-decoder.com/molmo-3-brings-open-source-3d-spatial-understanding-to-compact-vision-models/)"
```

The weights and training data are available on Hugging Face, and the code is on GitHub. The 8-billion-parameter version can be tried in Ai2 Playground.

Molmo 3 is the fourth and final release in Ai2’s Beyond the Model series. Earlier releases included DR Tulu 2, a research agent trained in a miniature internet that Ai2 built itself. In March, the institute introduced MolmoBot, a family of robotics models trained entirely in simulation. Recently, GPT-6 Astra significantly outperformed Ai2’s MolmoAct2 on tabletop tasks in the StationeryBench benchmark.

Dataist’s take: Molmo 3 combines open training data with strong results on some spatial tasks and in robotics. It does not outperform commercial models across every evaluation: Gemini 4 Argon, for example, is better at identifying objects, while specialized models lead on established benchmarks.
