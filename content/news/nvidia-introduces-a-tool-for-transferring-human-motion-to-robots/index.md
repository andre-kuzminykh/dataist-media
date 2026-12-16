---
lang: en
title: NVIDIA introduces a tool for transferring human motion to robots
teaser: 'NVIDIA has released the open-source SOMA Retargeter v0.2, a tool that adapts human movements to the proportions and joints of humanoid robots. It takes animation on a SOMA skeleton, calculates robot poses, and saves trajectories as CSV files for training control systems. The release includes examples and configurations for five robots: Unitree G1, Unitree H2, Booster T1, AgiBot X2 Ultra, and AgiBot A3T3. Movements can come from motion-capture recordings, be reconstructed from video, or be generated from text and pose constraints.'
published_at: '2026-11-13T17:11:17.674145+00:00'
listed_at: '2026-11-13T17:11:43.222225+00:00'
category: robotics
score: 0.8
source: https://developer.nvidia.com/blog/adapt-human-motion-for-robots-with-nvidia-soma-retargeter/
author: dataist_x_photo
translation: /news/nvidia-soma-retargeter-adaptiruet-dvizheniia-cheloveka-dlia-robotov/
---

=== HEADLINE ===

```figure
src: fig_0.jpg
caption: "Figure 1. The retargeting pipeline converts SOMA BVH motion into robot joint trajectories through scaling, inverse kinematics, and post-processing. Across many clips, the resulting animations can form a motion library for downstream reference preparation and policy training."
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/adapt-human-motion-for-robots-with-nvidia-soma-retargeter/)"
```

```figure
src: fig_1.jpg
caption: "Figure 2 . The BVH to CSV Converter displays the human source motion alongside the retargeted Unitree G1 motion, with controls for loading, retargeting, and saving the result."
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/adapt-human-motion-for-robots-with-nvidia-soma-retargeter/)"
```

```figure
src: fig_2.mp4
caption: "Figure 3. The source motion is a one-handed wave, but an unaligned reference pose makes Booster T1 hold both arms outward (left). After aligning the robot’s reference pose with the SOMA human reference, one hand waves beside its head while the other arm rests at its side (right). Both panels use the same input motion and IK settings, isolating the effect of reference-pose alignment."
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/adapt-human-motion-for-robots-with-nvidia-soma-retargeter/)"
```

```figure
src: fig_3.mp4
caption: "Figure 4. Experimental adaptation of human motion for MicroDuck and training of a motion-tracking controller. Left: SOMA Human Motion. Middle: SOMA Retargeting. Right: Trained controller in Isaac Lab and Newton."
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/adapt-human-motion-for-robots-with-nvidia-soma-retargeter/)"
```

```figure
src: fig_4.mp4
caption: "Figure 5. MotionBricks generates continuous motion for a SOMA human and Unitree G1 robot in the reference demos, with recent motion and target poses shown alongside each character."
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/adapt-human-motion-for-robots-with-nvidia-soma-retargeter/)"
```

NVIDIA introduces a tool for transferring human motion to robots
