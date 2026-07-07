# LEOD-jittor
Jittor reproduction of LEOD: Label-Efficient Object Detection for Event Cameras (CVPR 2024).

## Paper

- Title: LEOD: Label-Efficient Object Detection for Event Cameras
- Conference: CVPR 2024
- Official PyTorch implementation: https://github.com/Wuziyi616/LEOD

## Motivation

Event cameras provide low latency and high dynamic range, but event-based detection datasets are usually sparsely annotated due to the high temporal resolution of event data. LEOD addresses this problem from the perspective of weakly-/semi-supervised learning by generating reliable pseudo labels for unlabeled events.

## Reproduction Scope

The official implementation is built upon RVT and tailored to Slurm GPU clusters. This Jittor reproduction focuses on the core LEOD pipeline:

- supervised pre-training
- pseudo label generation
- time-flip test-time augmentation
- tracking-based pseudo label filtering
- soft anchor assignment
- self-training with real and pseudo labels

## Project Status

- [x] Repository initialized
- [x] README initialized
- [ ] Analyze official PyTorch implementation
- [ ] Environment configuration
- [ ] Dataset preparation
- [ ] Event tensor generation
- [ ] Detector implementation
- [ ] Supervised training
- [ ] Pseudo label generation
- [ ] Time-flip TTA
- [ ] Tracking-based filtering
- [ ] Soft Anchor Assignment
- [ ] Self-training
- [ ] Testing
- [ ] Visualization
