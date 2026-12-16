---
lang: en
title: NVIDIA brings Python-based inference to Jetson’s DLA
teaser: Launch native DLA inference on NVIDIA Jetson AGX Orin from Python with cuDLA
published_at: '2026-11-13T19:14:43.221122+00:00'
listed_at: '2026-11-13T19:14:55.237409+00:00'
category: robotics
score: 0.8
source: https://developer.nvidia.com/blog/run-native-dla-inference-in-python-on-nvidia-jetson-agx-orin-using-cudla/
author: dataist_x_photo
translation: /news/zapuskaite-nativnyi-inferens-dla-na-nvidia-jetson-agx-orin-iz-python-s-pomoshchi/
---

NVIDIA has introduced the `cuda.bindings.cudla` module, which lets applications control the Deep Learning Accelerator (DLA) on Jetson AGX Orin directly from Python. It connects the DLA to the GPU through shared CUDA streams: an application can send neural-network inference operations to the DLA while leaving preprocessing and postprocessing to the GPU. NVIDIA’s article walks through the full process, from loading a compiled model to reading its output, in nine steps that include setting up the device, allocating memory and synchronizing operations. The same interface also works on NVIDIA RTX Spark under Windows.

```figure
src: fig_0.jpg
caption: "Figure 1. Software stack: from a Python application to DLA hardware on Jetson Orin through cuda.bindings.cudla"
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/run-native-dla-inference-in-python-on-nvidia-jetson-agx-orin-using-cudla/)"
```

```figure
src: fig_1.jpg
caption: Figure 2. Compile a standalone DLA loadable once and run inference in Python with JetPack libcudla.so
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/run-native-dla-inference-in-python-on-nvidia-jetson-agx-orin-using-cudla/)"
```

=== HEADLINE ===

NVIDIA brings Python-based inference to Jetson’s DLA
