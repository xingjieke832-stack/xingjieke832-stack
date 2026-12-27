<div align="center">

<img src="assets/profile-hero.svg" alt="xiaoxin · 无人机、自主导航与多模态大模型" width="100%" />

**无人机系统 · 自主导航 · 多模态大模型**

[Flyshark 自主导航](https://github.com/xingjieke832-stack/flyshark-drone-research)　·　[栅格目标识别](https://github.com/xingjieke832-stack/fm9g4bv-rescue)　·　[RGB LoRA 训练](https://github.com/xingjieke832-stack/fm9g4bv-rgb-training)

</div>

## 关于我 · About me

你好，我是 **xiaoxin**。我关注无人机与具身智能，正在通过大学生创新创业训练项目研究 Flyshark 无人机复刻、自主导航与视觉定位，并通过 2026 无人系统具身智能算法挑战赛相关项目实践 FM9G4B-V 多模态模型的训练、评估和部署。

- **无人机与自主导航** — 围绕 ROS1、PX4/MAVROS、RealSense D435、VINS-Fusion、EGO-Planner 梳理参考工程，推进单机仿真、传感器与实机验证。
- **多模态模型工程** — 进行图像数据整理与边界框标注检查、BF16 LoRA 微调、JSON 推理、IoU 指标评估及模型产物校验与移植。
- **工程复现** — 重视训练日志、数据版本、原始预测、模型哈希和实验记录，持续完善 Ubuntu 本地部署与比赛系统接入方案。

## 技术栈 · Tech stack

**无人机参考工程与自主导航**

![ROS1 Noetic](assets/badges/ros1.svg) ![PX4](assets/badges/px4.svg) ![MAVROS](assets/badges/mavros.svg) ![RealSense D435](assets/badges/realsense.svg) ![VINS-Fusion](assets/badges/vins-fusion.svg) ![EGO-Planner](assets/badges/ego-planner.svg)

**多模态模型与微调**

![FM9G4B-V](assets/badges/fm9g4b-v.svg) ![PyTorch](assets/badges/pytorch.svg) ![Transformers](assets/badges/transformers.svg) ![PEFT](assets/badges/peft.svg) ![LoRA](assets/badges/lora.svg) ![BF16](assets/badges/bf16.svg) ![CUDA](assets/badges/cuda.svg)

**视觉数据与模型评估**

![Python](assets/badges/python.svg) ![Pillow](assets/badges/pillow.svg) ![JSON](assets/badges/json.svg) ![Bounding Box](assets/badges/bounding-box.svg) ![IoU / IoU50](assets/badges/iou.svg) ![SHA-256](assets/badges/sha256.svg)

**地图与工程环境**

![FAST-LIO](assets/badges/fast-lio.svg) ![Occupancy Grid](assets/badges/occupancy-grid.svg) ![Ubuntu](assets/badges/ubuntu.svg) ![Git](assets/badges/git.svg) ![Bash](assets/badges/bash.svg)

**在研与学习方向**

![ROS2 Jazzy](assets/badges/ros2.svg) ![ORB-SLAM3](assets/badges/orb-slam3.svg) ![Autonomous Navigation](assets/badges/navigation.svg) ![Obstacle Avoidance](assets/badges/avoidance.svg) ![Person Following](assets/badges/following.svg) ![Int4 / NF4](assets/badges/quantization.svg)

## GitHub 贡献统计 · Contribution activity

<p align="center"><a href="https://github.com/xingjieke832-stack"><img src="assets/contribution-stats.svg" width="100%" alt="过去 12 个月的 GitHub 贡献次数、提交、Issue、Pull Request、公开仓库及每日贡献热力图" /></a></p>

<p align="center"><sub>数据来自 GitHub 贡献日历 · 每日自动刷新 · <a href="https://github.com/xingjieke832-stack/xingjieke832-stack/actions/workflows/contribution-stats.yml">更新记录</a></sub></p>

## 项目展示 · Featured projects

### [Flyshark 无人机自主导航研究](https://github.com/xingjieke832-stack/flyshark-drone-research)

大学生创新创业训练项目。以 Flyshark / Fast-Drone-250 为参考工程，研究视觉惯性定位、飞控通信、路径规划和自主飞行。已建立 30 天推进计划、源码地图、实操手册和任务清单；仿真与实机运行结果待逐项验证。

<p align="center"><img src="assets/flyshark-reference.svg" alt="Flyshark 参考工程的数据流示意图" width="440" /><br><sub>参考工程架构 · 仿真与实机验证进行中</sub></p>

[研究任务](https://github.com/xingjieke832-stack/flyshark-drone-research/issues) · [项目文档](https://github.com/xingjieke832-stack/flyshark-drone-research#从哪里开始)

### [FM9G4B-V 无人搜救栅格目标识别](https://github.com/xingjieke832-stack/fm9g4bv-rescue)

完成三轮 BF16 LoRA 训练及同图评估，保存 adapter 权重、训练日志、逐图预测与实际地图离线验证。第 3 轮在相似生成图的 30 张旧回归集上平均 IoU 达 **0.5867**；实际地图定位仍待验收。

<p align="center"><img src="assets/rescue-grid-validation.png" alt="比赛镜像历史栅格图第二轮模型预测叠框，有明显位置偏差" width="440" /><br><sub>实际生成地图的离线预测叠框</sub></p>

[地图验证](https://github.com/xingjieke832-stack/fm9g4bv-rescue/tree/main/evaluation/competition_map) · [模型权重与复现](https://github.com/xingjieke832-stack/fm9g4bv-rescue#trained-artifact)

### [FM9G4B-V RGB 多模态训练](https://github.com/xingjieke832-stack/fm9g4bv-rgb-training)

完成四轮 RGB LoRA 实验，包括标注检查、数据拆分、跨批次评估与 adapter 移植。第 4 轮配置 **3,350 张训练图**、100 张验证和 100 张测试，共 **837 次优化步**；测试微平均精确率 50.5%、召回率 50.2%，比赛识别精度仍待验收。

<p align="center"><img src="assets/rgb-round4-preview.jpg" alt="RGB 第四轮随机预测预览，绿色真值框、红色预测框" width="440" /><br><sub>第四轮随机测试图预测与标注对照 · 绿色真值，红色预测</sub></p>

[第四轮训练报告](https://github.com/xingjieke832-stack/fm9g4bv-rgb-training/blob/main/progress/2026-09-19-rgb-round4.md) · [量化部署方案](https://github.com/xingjieke832-stack/fm9g4bv-rgb-training/blob/main/docs/QUANTIZATION.md)

## 正在推进 · Current focus

- 复现 Flyshark 单机仿真，验证 D435、IMU、视觉定位和飞控通信链路。
- 探索 ROS2 Jazzy 与 ORB-SLAM3，整理定位、导航和控制接口。
- 增加独立场景的多模态目标检测测试，分析漏检、误检与跨批次泛化表现。
- 推进 FM9G4B-V LoRA 权重合并、Int4/NF4 量化及本地 Ubuntu 推理服务的验证。

---

<p align="center"><sub>由真实项目、实验记录与技术文档持续更新 · <a href="https://github.com/xingjieke832-stack?tab=repositories">查看全部仓库</a></sub></p>
