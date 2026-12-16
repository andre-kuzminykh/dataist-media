---
lang: en
title: Nvidia’s China deal helped labs work around chip restrictions
teaser: Secret terms in Nvidia’s deal to acquire Israel’s Mellanox have drawn attention over a possible link to circumventing US export restrictions. According to CBS News, Chinese lab DeepSeek used Mellanox InfiniBand networking equipment to make up for the limited bandwidth of Nvidia H800 accelerators when training its V3 model. Those chips were less powerful versions of the H100, and their export to China was banned in 2023. The $6.9 billion deal stipulated that Chinese companies would retain access to Mellanox technologies and that critical developments would not be moved to the United States.
published_at: '2026-12-07T22:08:45.768338+00:00'
listed_at: '2026-12-07T22:08:59.975657+00:00'
category: ai
score: 0.8
source: https://techcrunch.com/2026/12/07/nvidias-secret-deal-with-beijing-regulators-helped-chinese-ai-labs-catch-up/
translation: /news/tainaia-sdelka-nvidia-s-vlastiami-pekina-pomogla-kitaiskim-ii-laboratoriiam-sokr/
---

## Mellanox acquisition terms

In 2019, Nvidia agreed to acquire Mellanox, an Israeli maker of high-speed networking equipment that connects servers to GPUs using the InfiniBand standard. Nvidia had spent years integrating the company’s equipment into its products. The deal was valued at $6.9 billion.

Chinese antitrust regulators agreed to approve the acquisition on the condition that Nvidia accept several undisclosed commitments. They were intended to guarantee Chinese companies access to Mellanox technologies. One condition barred the company from moving critical developments to the United States, where regulators could have restricted exports of networking equipment abroad.

Last week, Nvidia CEO Jensen Huang was asked about the arrangement in Congress. He explained that the agreement with the Chinese government was not secret, but had not been made public.

## How DeepSeek used InfiniBand

In 2024, DeepSeek was developing a model to compete with ChatGPT. The release of V3 was a notable event for open models. Andrej Karpathy called it a state-of-the-art language model trained on a ridiculously small budget.

Training cost the lab just under $6 million. To get the results it wanted from hardware that US labs considered outdated, DeepSeek had to find ways to work around its limitations. At the time, US labs mainly used H100 accelerators, while DeepSeek trained its model on the H800, an export-approved version of the H100 with slower interconnects. In 2023, exports to China of even these less powerful chips were restricted.

In its report on V3’s development, the researchers described a network configuration that helped make up for limited bandwidth when transferring data between GPUs. Each node was equipped with eight CX7 InfiniBand network cards, each rated at 400 Gbps, to increase the system’s ability to scale and compensate for the shortfall.

Mellanox networking equipment was not subject to the same restrictions as accelerators. It therefore appears to have helped Chinese labs work around restrictions on Nvidia chip shipments. CBS News first reported a connection between the Mellanox deal’s terms and DeepSeek’s use of InfiniBand networking technology. Nvidia did not respond to TechCrunch’s request for comment.

## Other ways to access chips

US export controls had other gaps, possibly more serious ones. Until last month, Chinese labs could remotely use the most advanced US chips through data centers in Southeast Asia, particularly in Malaysia.

Reports have also said that advanced Nvidia GPUs could be diverted from buyers who had formally acquired them legally to Chinese data centers. An analysis of leading Chinese open language models published last month found that most showed signs consistent with at least partial training on Nvidia’s advanced GB200 chips.

Dataist’s take: The Mellanox story shows that export restrictions on accelerators alone do not guarantee control over all the infrastructure needed to train models. In this case, networking equipment helped offset the H800’s limitations, while remote access to chips and possible shipment diversions point to other ways of obtaining advanced computing resources.
