---
lang: en
title: NVIDIA maps an AI-agent workflow for training Microduck in simulation
teaser: NVIDIA’s Microduck workflow is less a robot breakthrough than a demonstration of how much work sits between a prompt and a machine that can move through an obstacle course. AI agents plan the project and prepare assets; Isaac Sim and Newton model the environment; Isaac Lab trains a navigation policy; and RTX Spark evaluates it locally. NVIDIA also describes ways to narrow the gap between simulation and a physical robot, but stops short of detailing a hardware deployment.
published_at: '2026-10-23T15:08:55.730852+00:00'
listed_at: '2026-10-23T15:09:24.450481+00:00'
category: robotics
score: 0.8
source: https://developer.nvidia.com/blog/using-ai-agents-to-teach-robots-like-microduck-to-walk-in-simulation/
author: neuronium
translation: /news/nvidia-uchit-robotov-vrode-microduck-khodit-v-simuliatsii-s-pomoshchiu-ii-agento/
---

## From prompt to a simulated course

The process starts with Hermes and NVIDIA Nemotron 3.5 Bolt turning a project prompt into a plan for Microduck. The plan covers the robot’s capabilities and unknowns, the course layout, asset creation, simulation and testing. Astra then receives a handoff package with the plan, reference images, an asset inventory and execution instructions.

```figure
src: fig_0.jpg
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/using-ai-agents-to-teach-robots-like-microduck-to-walk-in-simulation/)"
```

```figure
src: fig_1.jpg
caption: Figure 2. Concept image and asset extraction from the obstacle course
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/using-ai-agents-to-teach-robots-like-microduck-to-walk-in-simulation/)"
```

```figure
src: fig_2.jpg
caption: Figure 3. Turning the task prompt into an environment plan
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/using-ai-agents-to-teach-robots-like-microduck-to-walk-in-simulation/)"
```

The workflow assigns distinct jobs to the tools:

```figure
src: fig_4.jpg
caption: Figure 5. Obstacle-course assets created with Astra and assembled in Isaac Sim
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/using-ai-agents-to-teach-robots-like-microduck-to-walk-in-simulation/)"
```

```figure
src: fig_5.jpg
caption: Figure 6. The assembled environment in Isaac Sim
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/using-ai-agents-to-teach-robots-like-microduck-to-walk-in-simulation/)"
```

```cards
- Hermes and Nemotron prepare the project and organize the handoff.
- Astra creates and assembles course assets.
- Isaac Sim provides the simulated environment and sensor rendering.
- Newton models the robot’s physical interactions.
- Isaac Lab trains and evaluates the robot’s policy.
```

Astra can use FreeCAD to create editable geometry and Blender to add details and materials. The resulting objects are exported as USD assets. The process can also draw on the free SimReady Central Library, which contains more than 2,000 OpenUSD assets ready for simulation.

```figure
src: fig_6.jpg
caption: "Figure 7. Simulation loop from observations to policy actions, simulated motion, and updated observations"
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/using-ai-agents-to-teach-robots-like-microduck-to-walk-in-simulation/)"
```

```figure
src: fig_7.mp4
caption: "Figure 8. Parallel training in NVIDIA Isaac Lab, with simulated Microducks traversing ramps and platforms while learning to maintain balance"
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/using-ai-agents-to-teach-robots-like-microduck-to-walk-in-simulation/)"
```

```html
<figure class="my-10 md:my-14 fade-in max-w-4xl mx-auto w-full"><div class="arxiv-chart flex flex-col items-center"><img src="https://dataist.ai/news/nvidia-maps-an-ai-agent-workflow-for-training-microduck-in-simulation/fig_3.jpg" alt="Figure 4. FreeCAD modeling (left), Blender materials (middle), and the final asset (right), orchestrated by Astra" class="w-full object-contain rounded-lg">
<p class="text-sm md:text-base text-gray-800 dark:text-gray-300 mt-5 text-center font-mono max-w-3xl leading-relaxed">Figure 4. FreeCAD modeling (left), Blender materials (middle), and the final asset (right), orchestrated by Astra</p><figure class="my-10 md:my-14 fade-in max-w-4xl mx-auto w-full"><div class="arxiv-chart flex flex-col items-center"><video src="https://dataist.ai/news/nvidia-maps-an-ai-agent-workflow-for-training-microduck-in-simulation/fig_8.mp4" class="w-full object-contain rounded-lg" autoplay loop muted playsinline preload="metadata"></video><p class="text-sm md:text-base text-gray-800 dark:text-gray-300 mt-5 text-center font-mono max-w-3xl leading-relaxed">Figure 9. Testing a Microduck policy in Isaac Sim on RTX Spark</p><p class="text-xs md:text-sm text-gray-500 dark:text-gray-400 mt-2 text-center font-mono">Source: <a href="https://developer.nvidia.com/blog/using-ai-agents-to-teach-robots-like-microduck-to-walk-in-simulation/" target="_blank" rel="noopener nofollow" class="underline hover:no-underline">developer.nvidia.com</a></p></div></figure>
<p class="text-xs md:text-sm text-gray-500 dark:text-gray-400 mt-2 text-center font-mono">Source: <a href="https://developer.nvidia.com/blog/using-ai-agents-to-teach-robots-like-microduck-to-walk-in-simulation/" target="_blank" rel="noopener nofollow" class="underline hover:no-underline">developer.nvidia.com</a></p>
</div></figure>
```

## Training is the measurable part

Once the course is assembled in Isaac Sim, Isaac Lab runs many Microduck simulations in parallel. A reinforcement-learning algorithm uses the outcomes of the robot’s actions to improve its policy. For the obstacle task, the robot must navigate ramps and uneven surfaces while maintaining its balance. Training uses depth-camera data and information about the robot’s state.

NVIDIA reports a run with 4,096 parallel environments on a workstation equipped with an NVIDIA RTX PRO 6000 Blackwell Workstation Edition GPU. After training, the selected policy is tested in Isaac Sim on RTX Spark. The evaluation tracks whether Microduck completes the course, falls, collides or stops making progress.

```facts cols=2
4,096 | parallel environments
NVIDIA RTX PRO 6000 Blackwell Workstation Edition | GPU
```

## The difficult handoff is still ahead

NVIDIA’s account gives a detailed route from project brief to simulated evaluation, but not a full account of running the policy on physical hardware. The company points to Isaac Lab’s Better Actuator Models, which can represent servo delays, mechanical backlash and voltage drops, and to randomized simulation conditions that expose policies to variation in physics and sensor noise. Tests on the real robot can then guide another cycle of simulation and training.

I think the important claim here is not that an agent can design an obstacle course. It is that the workflow connects planning, asset production, physics simulation and policy evaluation in one pipeline. The announcement says much less about how reliably the resulting policy transfers to Microduck, or how much human intervention each stage requires. Until that handoff is demonstrated, the workflow is a useful account of the machinery around robot learning—not evidence that the machinery has made deployment routine.
