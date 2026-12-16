---
lang: en
title: NVIDIA shows how Alpamayo trains robots for reasoning-based navigation
teaser: NVIDIA showed how to train robots for reasoning-based navigation with Alpamayo
published_at: '2026-12-03T15:08:03.142644+00:00'
listed_at: '2026-12-03T15:08:29.672716+00:00'
category: robotics
score: 0.9
source: https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/
translation: /news/nvidia-pokazala-kak-obuchat-robotov-navigatsii-na-osnove-rassuzhdenii-s-alpamayo/
---

NVIDIA introduced Alpamayo 2 Edge for Robotics, a 2-billion-parameter vision-language-action model for indoor and outdoor robot navigation. It plans routes from camera images and natural-language instructions. In navigation tests, it achieved the highest task success rate among the models compared, despite being the smallest. NVIDIA also published fine-tuning recipes for humanoids and off-road driving: after three epochs on 60 scenarios, trajectory prediction error fell by 67%, while a mixture-of-experts setup cut off-road error by 13.0% and recovered 5.6% of on-road accuracy.

```figure
src: fig_0.jpg
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

```figure
src: fig_1.mp4
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

## NVIDIA expands Alpamayo for humanoids and off-road tasks

```video outside
src: "https://dataist.ai/news/nvidia-pokazala-kak-obuchat-robotov-navigatsii-na-osnove-rassuzhdenii-s-alpamayo/vid_0.mp4#t=0.1"
caption: Video 1. A humanoid navigation training episode
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

## Navigation beyond cars

NVIDIA is extending Alpamayo to humanoids, industrial machinery, autonomous mobile robots and quadruped robots. Navigation is the first step toward a reasoning-based autonomous control system designed for different types of robots.

Alpamayo 2 Edge for Robotics builds on the architecture of the automotive model Alpamayo 2 Edge. It was trained on real and synthetic navigation data. The model perceives its surroundings and spatial relationships, then predicts waypoints from camera images and natural-language instructions. Each waypoint is defined by x and y coordinates and a yaw angle; executing the route requires a compatible motion controller.

The model supports up to four cameras: front, rear, left and right. The camera setup and observation history can be configured for a robot’s sensors and tasks. Together with optimization methods already available, this enables real-time inference on NVIDIA Jetson Thor.

The tests covered navigation from room to room, travel between different rooms and reaching target objects. The success rate measures the percentage of episodes in which the task was completed. The tests also separately assessed navigation to objects from familiar and unfamiliar categories. With 2 billion parameters, Alpamayo 2 Edge for Robotics achieved the highest success rate across all four evaluations while remaining the smallest model compared.

```figure
src: fig_2.jpg
caption: Figure 2. The Alpamayo 2 Edge for robotics leads in room-to-room and room-across-room navigation benchmarks
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

```figure
src: fig_3.jpg
caption: Figure 3. The Alpamayo 2 Edge for robotics leads in object goal navigation benchmarks
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

## How the humanoid robot was fine-tuned

For navigation, a humanoid receives a history of frames from a camera mounted on its head, along with an instruction. The model assesses the scene relative to the goal and predicts eight future waypoints. A separate whole-body controller turns them into coordinated movements. As the robot moves, new frames are fed into the model, which generates the next set of waypoints, closing the loop between navigation and execution.

The evaluation environment was VLN-CE, a benchmark for following instructions in simulated indoor spaces. Unlike navigation on a predefined graph, it has the robot move through continuous space. MuJoCo simulated the humanoid’s physics, while the SONIC whole-body controller executed the predicted waypoints. Evaluation ran in a closed loop: the camera supplied updated observations, and the model planned a new route each time.

Fine-tuning was tested on examples of a Unitree G1 robot moving through Matterport3D scenes. A run counted as successful if the robot reached the instructed goal. The model preparation process involved the following steps.

```cards numbered
1. **Load the model and check its parameters.** After configuring the environment, load `Alpamayo2EdgeRoboticsConfig` from the model directory. Check the output for the model type, supported robot types and the number of points per prediction. The code example shows how to retrieve the configuration from the `EDGE_ROBOTICS_MODEL` environment variable.
```

```prompt System code
import os

from alpamayo2_edge_robotics.config import Alpamayo2EdgeRoboticsConfig

config = Alpamayo2EdgeRoboticsConfig.from_pretrained(os.environ["EDGE_ROBOTICS_MODEL"])
print("model type:          ", config.model_type)
print("embodiments:         ", config.embodiment_names)
print("waypoints:           ", config.action_horizon, "per prediction, each [forward_m, left_m, yaw_rad]")
```

The model predicts eight points, each containing an x and y position and a yaw angle, for an output size of 8 × 3. The prediction horizon depends on the time interval between points. Coordinates are expressed in meters in the robot’s body coordinate system, and the angle is in radians.

```cards numbered
2. **Measure the baseline result.** Run the VLN-CE evaluation from the root of the inference repository. It uses the simulator, VLN-CE data and the SONIC controller.
```

```prompt Код
bash data/g1/setup.sh
bash evaluation/VLN-CE/scripts/eval_g1.sh "$EDGE_ROBOTICS_MODEL"
```

```cards numbered
3. **Prepare route recordings.** The repository includes the `data/g1/dataset` dataset: 1,992 episodes of Unitree G1 routes through Matterport3D scenes, formatted in LeRobot format. Each episode contains a natural-language instruction, the robot’s and its head camera’s pose at each step, and eight future waypoints in the model’s format. The dataset contains no images; frames must be rendered from your own copy of the Matterport3D scenes.
```

```prompt Код
export DATASET_DIR=/path/to/rendered_dataset
"$HABITAT_PYTHON" -m a2e_robotics_rendering render-lerobot \
    --dataset data/g1/dataset --scenes "$VLNCE_DATA_ROOT/scene_datasets" --out "$DATASET_DIR" \
    --gpus 0,1,2,3,4,5,6,7
```

The command rewrites the dataset, adding frames for every step. Processing takes about six minutes on eight GPUs and requires about 15 GB of disk space. The visualization script lets you select an episode and create an MP4 showing the head-camera frames, the instruction and an external view of the robot’s route. The video helps compare the observations and command with the robot’s movements in the recording.

```prompt Код
"$HABITAT_PYTHON" data/g1/episode_video.py --episode-index 501 --out sample.mp4
```

```cards numbered
4. **Fine-tune the model on humanoid routes.** The fine-tuning recipe uses the Alpamayo 2 Edge SFT infrastructure. The model starts from a robotics checkpoint, takes instructions and a history of frames from the head camera as input, and uses the recorded future route points as target outputs. Before running it, prepare a rendered dataset, train the model and export the result to a checkpoint compatible with the inference package.
```

```prompt Код
# After the recipe README's Installation section, before its prepare command:
export MODEL_DIR="$EDGE_ROBOTICS_MODEL"        # the checkpoint of Step 1
export DATASET_DIR=/path/to/rendered_dataset   # the dataset rendered in Step 3

# After the prepare step, train:
torchrun --standalone --nproc_per_node 8 -m alpamayo2edge_robotics_sft.train \
  --config-name sft_indoor \
  model.pretrained_model_name_or_path="$EDGE_ROBOTICS_MODEL" \
  data.prepared_dir="$PREPARED_DIR" \
  paths.output_dir="$OUTPUT_DIR/run"
```

This loads the humanoid navigation settings and starts supervised training. Training loss can be monitored as the model learns. The recipe documentation covers environment setup, hardware requirements and changes to training parameters.

```cards numbered
5. **Compare the model before and after fine-tuning.** For the trained checkpoint, rerun the VLN-CE evaluation without changing the episodes, initial conditions, SONIC controller or MuJoCo physics settings. The run saves its results to a separate directory.
```

```prompt Код
bash evaluation/VLN-CE/scripts/eval_g1.sh "$EXPORT_DIR" --out outputs/g1-eval-finetuned
```

Comparing task success rates shows whether the robot is reaching its goal safely more often. Videos of the same route, with the same instruction and starting position, help show how the robot follows the path, responds to turns and approaches the goal.

```cards numbered
6. **Prepare the model for deployment on a device.** To deploy a fine-tuned model on NVIDIA Jetson Thor, the Alpamayo 2 Edge acceleration recipe can serve as a starting point. It describes model export, quantization and inference optimization; the configuration must be adapted to the checkpoint and target platform.
```

```video outside
src: "https://dataist.ai/news/nvidia-pokazala-kak-obuchat-robotov-navigatsii-na-osnove-rassuzhdenii-s-alpamayo/vid_1.mp4#t=0.1"
caption: Video 2. Humanoid navigation performance before and after fine-tuning
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

## Off-road driving

Alpamayo 2 Edge can be adapted for off-road tasks, from approaching and stopping near an object to driving on slopes and uneven terrain. NVIDIA tested the model in two simulations built on NVIDIA Isaac Sim: a quarry and a mining site. NVIDIA Newton simulated vehicle dynamics.

### Approach and stop in a quarry

To test approach-and-stop behavior in a quarry, the team prepared reference trajectories. Alpamayo 2 Edge was evaluated in a closed-loop simulation without being fine-tuned for this task: its predicted trajectories guided the vehicle and affected subsequent observations.

The model was not trained on off-road datasets, but it navigated the simulation across different lighting conditions, approach angles, distances to the goal and directions of travel. In low-sun, bright-sun and overcast conditions, the average minimum displacement error across six predictions (minADE@6) was 0.335 m, while the minimum final displacement error (minFDE@6) was 0.828 m. The “@6” means that, for each metric, the lowest error among six predicted trajectories was selected.

```video
src: "https://dataist.ai/news/nvidia-pokazala-kak-obuchat-robotov-navigatsii-na-osnove-rassuzhdenii-s-alpamayo/vid_3.mp4#t=0.1"
caption: "Video 4. Zero-shot closed-loop navigation with Alpamayo 2 Edge in Isaac Sim across variations in lighting, approach angle, and distance (2X speedup)"
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

NVIDIA said developers can adapt the model to their own tasks using the published SFT recipe. As an example, the company cited Caterpillar: according to NVIDIA, the manufacturer used simulated and real recordings to fine-tune Alpamayo 2 Edge for one of its construction machines.

### Fine-tuning for a mining site

Slopes and changes in terrain at the mining site required the model to be adapted. NVIDIA Isaac Sim was used to create about 60 scenarios with reference trajectories, varying the starting positions, approach angles, lighting and other conditions. The Alpamayo 2 Edge checkpoint was fine-tuned using the SFT recipe. In simulation, the vehicle became better at reaching its goal after training.

After three epochs on 60 scenarios, average minADE on the validation data fell by 67%, from 1.61 to 0.53 m. These results indicate that a relatively small dataset can be used to adapt the model for off-road driving. The SFT recipe is intended to extend this approach to other types of machinery and conditions.

```video
src: "https://developer.download.nvidia.com/devblogs/Epoch3_StableLighting.mp4#t=0.1"
caption: "Video 5. Closed-loop navigation after post-training Alpamayo 2 Edge, showing predicted trajectories and reasoning as the vehicle approaches a stationary truck"
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

### How the models for road and off-road driving were combined

Fine-tuning a model for off-road driving can hurt its performance on roads, its original domain. In a separate experiment, NVIDIA tested whether a mixture-of-experts (MoE) setup could combine the skills of two models using trainable routers. The off-road expert was an Alpamayo 2 Edge checkpoint fine-tuned on the TartanDrive dataset.

The models were compared using minADE@6, the minimum average displacement error across six predictions over the first five seconds. For each observation, the trajectory with the lowest average error across the x and y coordinates was selected. A lower error in meters means a more accurate prediction.

Across 3,144 validation observations from TartanDrive 2.0, MoE reduced minADE by 13.0% relative to the original model. Across 1,055 validation observations from the NVIDIA Physical AI Open Datasets for autonomous vehicles, MoE reduced error by 5.6% relative to the off-road expert. According to the experiment, the setup recovered some on-road accuracy while retaining the off-road improvements.

```figure
src: fig_4.jpg
caption: "Figure 4. Alpamayo 2 Edge validation minADE@6 on TartanDrive. Comparison of the unmodified driving checkpoint, the off-road SFT expert, and the MoE"
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

```figure
src: fig_5.jpg
caption: "Figure 5. Alpamayo 2 Edge validation minADE@6 on the NVIDIA Physical AI Open Datasets for autonomous vehicles. Comparison of the unmodified driving checkpoint, the off-road SFT expert, and the MoE"
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

For the comparison, the original model, the off-road expert after SFT and the MoE variant were evaluated on the same observations, with matching sampling settings within each dataset. TartanDrive used two physical stereo cameras and five consecutive frames from each. The road dataset used the original configuration of six cameras and 22 images. In both cases, the models used 20 previous poses and were trained and evaluated on trajectories only, without navigation instructions or training on chains of causation (CoC). For evaluation, six trajectory variants were generated using the original ten-step Euler flow-matching method.

The videos compare the predictions. On the road dataset, MoE follows the recorded trajectory more accurately than the off-road expert, while on TartanDrive it outperforms the original Alpamayo 2 Edge model.

```video
src: "https://dataist.ai/news/nvidia-pokazala-kak-obuchat-robotov-navigatsii-na-osnove-rassuzhdenii-s-alpamayo/vid_5.mp4#t=0.1"
caption: Video 6. Off-road trajectory prediction on TartanDrive sample data. The MoE follows the recorded trajectory more accurately than the base Alpamayo 2 Edge model in this selected example
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

```video
src: "https://dataist.ai/news/nvidia-pokazala-kak-obuchat-robotov-navigatsii-na-osnove-rassuzhdenii-s-alpamayo/vid_6.mp4#t=0.1"
caption: Video 7. On-road trajectory prediction on the NVIDIA Physical AI Open Datasets for autonomous vehicles. The MoE follows the recorded trajectory more accurately than the off-road SFT expert in this selected example
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```

The full workflow—training the expert, tuning the router, calibration and evaluation—is described in the Alpamayo 2 Edge MoE training recipe.

## Resources and authors

For humanoid navigation, NVIDIA recommends using the fine-tuning recipe and Alpamayo 2 Edge for Robotics checkpoint, then comparing results under identical closed-loop evaluation conditions. For off-road driving, SFT and MoE recipes have been published. The Alpamayo 2 Edge acceleration recipe is offered as a starting point for deployment on a target platform.

Additional resources are available through Jetson AI Lab and NVIDIA Alpamayo Developer Hub. Information about the model family is on the NVIDIA Alpamayo overview page, and implementation discussions take place on the Alpamayo developer forum. The model was also covered in a livestream of themed sessions at NVIDIA GTC in Washington.

The publication was prepared with contributions from Yu Wang, Shuhan Tang, Yuxin Chen, Yuxiao Chen, Wenyan Cong, Zheng Lian, Yulong Cao, Wenjie Luo, Yan Wang, Boris Ivanovich, Marco Pavone and Wonsik Han.

Dataist's take: The results show how one model can be adapted to different robots and conditions using demonstrations and specialized experts. However, the reported metrics come from simulations and specific datasets; the source does not say how well these results transfer to other real-world scenarios.

```video outside
src: "https://developer.download.nvidia.com/devblogs/humanoid_nav_video_3.mp4#t=0.1"
caption: Video 3. A humanoid robot follows navigation instructions indoors using Alpamayo 2 Edge for robotics
source: "Source: [developer.nvidia.com](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/)"
```
