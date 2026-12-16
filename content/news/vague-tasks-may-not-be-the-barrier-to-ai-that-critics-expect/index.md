---
lang: en
title: Vague tasks may not be the barrier to AI that critics expect
teaser: Vague, open-ended tasks may not be the insurmountable barrier to AI that critics expect
published_at: '2026-12-13T14:07:49.159791+00:00'
listed_at: '2026-12-13T14:08:05.938614+00:00'
category: ai
score: 0.8
source: https://the-decoder.com/messy-open-ended-tasks-might-not-be-the-permanent-wall-for-ai-that-critics-expect/
translation: /news/rasplyvchatye-zadachi-s-otkrytym-finalom-mogut-okazatsia-ne-toi-nepreodolimoi-pr/
---

Benjamin Todd’s analysis shows that AI is quickly improving at skills that are hard to assess against clear rules, such as judgment and strategic thinking. Benchmark results and METR research show that the length of tasks models can complete doubles every few months, even when instructions are vague. Todd believes that additional compute, more efficient training and feedback could make complex tasks that take weeks of work more accessible.

## AI is learning to handle tasks without clear success criteria

Critics often argue that AI advances mainly where results are easy to verify, and struggles more with tasks that require judgment, creativity and strategic thinking. Todd considers this contrast misleading: models are still weaker in areas that are difficult to assess than in mathematics and programming, but they are improving quickly there too.

In his analysis of verifiable tasks, Todd draws on benchmarks and real-world examples published through the end of 2026. In his view, difficulty measuring results is not an insurmountable barrier for AI: these tasks require more sophisticated feedback, more data and more compute.

## Skills that are hard to measure

The LMCA benchmark from Redwood Research tests reasoning about philosophical questions. Extrapolating from current trends, Todd suggests that models could reach human expert level in early 2028. The extremely difficult TASTE benchmark from Anthropic has yet to show clear progress. Todd argues, however, that the test may not be sensitive enough to distinguish between models at their current level. A similar pattern appeared with difficult mathematics problems: models from GPT-1 to GPT-4 scored almost zero on them for a long time.

```figure
src: fig_0.jpg
caption: "On the LMCA benchmark for philosophical reasoning, AI models are quickly approaching human-expert level. | Image: Redwood Research / Benjamin Todd"
source: "Source: [the-decoder.com](https://the-decoder.com/messy-open-ended-tasks-might-not-be-the-permanent-wall-for-ai-that-critics-expect/)"
```

Examples from 2026 show AI making progress in areas once considered uniquely human:

```figure
src: fig_1.jpg
caption: "In METR's TH2 dataset of easy-to-verify tasks, the estimated doubling time was about 1.6 months, compared with about 2.8 months in the separate, broader TH1.1 dataset. That comparison doesn't establish that verifiability alone explains the difference. | Image: METR / Benjamin Todd"
source: "Source: [the-decoder.com](https://the-decoder.com/messy-open-ended-tasks-might-not-be-the-permanent-wall-for-ai-that-critics-expect/)"
```

```cards
- New models, including GPT-6.2, solve increasingly difficult legal problems on the Harvey LAB benchmark.
- At hedge funds, models perform in a few hours financial analysis that takes people weeks.
- AI helps write a substantial portion of one in every five published books.
- Models outperform people in strategic deception games, such as Blood on the Clocktower.
- AI solves the Navier–Stokes problem and produces a proof more than 100 pages long.
- Models coordinate cyberattacks that last several days.
```

## How quickly task length is growing

If AI were improving only on tasks with easily verifiable results, progress on less clearly defined assignments should slow noticeably. Todd’s analysis finds that METR’s data largely do not show this, although such measurements have limitations.

METR tracks the duration of tasks that models can successfully complete in areas such as software development. Since 2024, the maximum task length has doubled every three to five months. More recently, this period has become even shorter for Anthropic’s internal models.

According to Todd’s analysis, models generally perform worse on tasks with vague instructions, but improve at roughly the same rate as they do on tasks with clear requirements. He sees a similar pattern in benchmarks based on real jobs from the Upwork platform and in research data from OpenAI and Google DeepMind.

Todd divided observed and estimated rates of task-length growth into three categories:

```cards
- **Mathematics problems with easily verifiable answers:** task length may double every one to two months.
- **Many digital knowledge-work tasks and AI agent tasks:** across several datasets, the doubling period is two to five months.
- **Open-ended creative and physical tasks:** progress may be slower, with task length doubling every three to ten months. But Todd stresses that this does not mean progress has stopped.
```

## Feedback and compute

Reinforcement learning can improve AI on tasks with imprecise criteria, too. Todd argues that no task is strictly unverifiable; what varies is the time and money needed to obtain a useful signal about the result.

Creating and evaluating a single novel takes as much compute as 100 short essays. However, Todd estimates that additional accelerators and more efficient algorithms increase effective training compute tenfold each year. That means long projects, including writing novels, are becoming achievable too, even if they take longer.

People reviewing the work, other models or, in time, sales data can provide a signal of success. Todd notes that OpenAI and Anthropic are not yet even training models specifically for many of these areas. They are currently focused on building an AI-powered automated researcher, while coding agents are already bringing in enough money to cover operating expenses.

Early reasoning models, including OpenAI’s o1 and DeepSeek-R1, improved their results on legal benchmarks as well as mathematics tests and programming tasks. They were probably not additionally trained on legal knowledge to do so. Todd sees this as evidence that techniques for checking one’s work, comparing hypotheses and finding the source of an error can transfer from one area to another.

## Learning from experience and developing new algorithms

Todd sees the ability to keep learning from experience as the main obstacle for AI in complex professions. It takes a person about ten years to become a McKinsey partner or a leading semiconductor design engineer. An AI system often needs a million times more data. Loading information into the context window is expensive and can cover only a few days of work.

At the same time, models are becoming more efficient: they need less data and compute to achieve the same quality. The cost of running models at a given quality level is falling by 90% a year. In Todd’s view, the fact that people need only a small fraction of the data to learn points to the possibility of building much more efficient algorithms.

Todd argues that the search for such algorithms is itself easy to measure and verify: during training, clear metrics quickly show whether a new method helps a model learn. If AI systems begin optimizing their own algorithms, he estimates, they could compress five years of research into less than six months and create general-purpose agents that adapt as they learn.

For now, Todd does not see a shortage of data as the main constraint. But he acknowledges that running out of human-created data could slow progress. Another challenge is the need to accumulate experience that takes years to acquire.

Todd estimates that the data currently available for training should last at least until 2030. AI companies now spend less than 5% of their budgets on data collection, and simulations could provide the missing examples. Agents operating inside companies may eventually accumulate substantial practical experience in a few months by analyzing every email and every video meeting.

AI’s impact on jobs remains limited, but Todd considers this a lagging indicator. Companies need time to adopt the technology, and every job consists of many small tasks. So even a few gaps in a model’s knowledge may still prevent it from automating an entire job.

Todd’s calculations imply a nonlinear economic effect: if AI does 50% of the work, human productivity doubles; at 90%, it increases tenfold; at 99%, the system becomes almost autonomous. Todd’s broader forecast remains speculative: if current trends continue, AI systems could independently handle a growing share of tasks that take several weeks within two years.

According to Todd, this depends on progress in three areas: the ability to exercise judgment in research, continuous learning from experience and improvements to their own algorithms. The source cuts off at this point, so it does not elaborate on the third area in the list.

Dataist’s take: Todd’s data point to growth in task length, but do not prove that models can already carry out complex work autonomously for weeks. His forecast depends on further improvements in algorithms and feedback quality, as well as AI adoption by companies; Todd himself notes that accumulating experience and data availability could slow progress.
