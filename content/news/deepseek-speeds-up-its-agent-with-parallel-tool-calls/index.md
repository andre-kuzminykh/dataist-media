---
lang: en
title: DeepSeek speeds up its agent with parallel tool calls
teaser: 'DeepSeek has released an update to its open model DeepSeek-V4.1-Flash: version DeepSeek-V4.1-Flash-1214. It can call multiple tools at once, which should reduce waiting and speed up task completion; according to the company, the total volume of responses has barely changed. On some benchmarks, the model delivers better results in less time than its predecessor. The update is available on DeepSeek’s website and app, and through its API; the weights are published on Hugging Face and ModelScope under the MIT license.'
published_at: '2026-12-14T16:12:02.355364+00:00'
listed_at: '2026-12-14T16:12:17.095643+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/deepseeks-v4-1-flash-1214-update-speeds-up-agents-with-parallel-tool-calls-and-expanded-computer-control/
translation: /news/obnovlenie-deepseek-v4-1-flash-1214-uskoriaet-rabotu-agentov-blagodaria-parallel/
---

## Speed and results

DeepSeek-V4.1-Flash-1214 builds on DeepSeek-V4.1-Flash and DeepSeek-V4.1-Flash-1017. The main change is parallel tool calling: instead of performing operations one after another, the model can run several at once, reducing intermediate steps and wait time.

The company considers the model’s overall performance comparable to that of open models many times larger. DeepSeek acknowledges, however, that the update still trails comparable closed models. The source also notes that the release came relatively late: OpenAI and Anthropic are already preparing to introduce a new generation of mid-range models, while DeepSeek narrowed the gap faster in previous releases. The author asks whether US restrictions on China may have played a role.

A closed benchmark from Tsinghua University, comprising 65 research-level problems, was used to assess mathematical ability. For coding-agent evaluations, DeepSeek used Claude Code as the environment for running and assessing the model. According to the company, the model improved its results on the DeepSWE v1.1 coding tasks and the long-running Terminal-Bench 4.1 tasks, while taking less time to complete them.

```figure
src: fig_0.jpg
caption: "V4.1-Flash-1214 achieves higher Pass@1 scores in less time than its predecessor, V4.1-Flash-1017, on both DeepSWE v1.1 and Terminal-Bench 4.1. Deepseek says that's a major improvement in the trade-off between quality and runtime. | Image: Deepseek"
source: "Source: [the-decoder.com](https://the-decoder.com/deepseeks-v4-1-flash-1214-update-speeds-up-agents-with-parallel-tool-calls-and-expanded-computer-control/)"
```

## Computer control and 3D scenes

DeepSeek says the model is better at sustained computer control. With a suitable agent framework, the necessary permissions and clear instructions, it can read the screen, operate a computer in the background and carry out complex tasks. The company provides a guide to setting it up.

For prompt-based 3D scene creation, DeepSeek says the model can reconstruct complex scenes in motion from video and a few examples.

The company also reports improvements in two skills needed to train custom models: kernel development and framework design. DeepSeek links this to progress toward models that can improve themselves, but provides no details in its announcement.

```figure
src: fig_1.jpg
caption: "DeepSeek-V4.1-Flash-1214 substantially outperforms its predecessors, V4.1-Flash-1017 and V4-Pro, on both internal AI self-improvement benchmarks: Internal-RSI-Infra-Bench and Internal-Ascend-Kernel-Bench | Image: Deepseek"
source: "Source: [the-decoder.com](https://the-decoder.com/deepseeks-v4-1-flash-1214-update-speeds-up-agents-with-parallel-tool-calls-and-expanded-computer-control/)"
```

```video outside
src: "https://dataist.ai/news/obnovlenie-deepseek-v4-1-flash-1214-uskoriaet-rabotu-agentov-blagodaria-parallel/vid_0.mp4#t=0.1"
source: "Source: [the-decoder.com](https://the-decoder.com/deepseeks-v4-1-flash-1214-update-speeds-up-agents-with-parallel-tool-calls-and-expanded-computer-control/)"
```

## Libraries for production use

For use in production systems, DeepSeek has released Deepseek-recipe on GitHub, a set of Rust libraries with Python bindings. They convert requests from the Messages, Chat Completions and Responses API formats into DeepSeek’s internal conversation format.

The libraries also encode prompts or token IDs for DeepSeek V4 and V4.1, and parse model responses. These include reasoning steps, tool calls, images and generation parameters. Running the model and tools, as well as sending data over HTTP, remains the responsibility of the application that calls the libraries.

## API access and pricing

The model is called `deepseek-flash` in the API; the way to call it has not changed. The API still accepts the old names `deepseek-v4-flash` and `deepseek-v4-flash-vision-exp`, although the corresponding models are no longer supported. Requests using those names are now routed to DeepSeek-V4.1-Flash-1214 at the existing Flash price.

Dataist's take: the update combines speed gains from parallel tool calls with improvements in long-running computer tasks and internal benchmarks. DeepSeek has not disclosed details about progress in models improving themselves, however, and by the company’s own account, the new version still trails comparable closed models.

```video outside
src: "https://dataist.ai/news/obnovlenie-deepseek-v4-1-flash-1214-uskoriaet-rabotu-agentov-blagodaria-parallel/vid_1.mp4#t=0.1"
source: "Source: [the-decoder.com](https://the-decoder.com/deepseeks-v4-1-flash-1214-update-speeds-up-agents-with-parallel-tool-calls-and-expanded-computer-control/)"
```
