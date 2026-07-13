# LEOD-jittor

Jittor reproduction of **LEOD: Label-Efficient Object Detection for Event Cameras**
(CVPR 2024).

This repository is an in-progress port of the official PyTorch implementation:
https://github.com/Wuziyi616/LEOD

## Paper

- Title: LEOD: Label-Efficient Object Detection for Event Cameras
- Conference: CVPR 2024
- Official PyTorch implementation: https://github.com/Wuziyi616/LEOD
- arXiv: https://arxiv.org/abs/2311.17286

## Motivation

Event cameras provide low latency and high dynamic range, but event-based
detection datasets are usually sparsely annotated due to the high temporal
resolution of event data. LEOD addresses this problem from the perspective of
weakly-/semi-supervised learning by generating reliable pseudo labels for
unlabeled events.

## Reproduction Scope

The official implementation is built upon RVT and is tailored to Slurm GPU
clusters. This Jittor reproduction focuses on the core LEOD pipeline:

- supervised pre-training
- pseudo label generation
- time-flip test-time augmentation
- tracking-based pseudo label filtering
- soft anchor assignment
- self-training with real and pseudo labels

## Current Status

This repository currently contains the engineering scaffold and porting plan.
The model, dataset pipeline, losses, and evaluation are intentionally marked as
TODO until each module is verified against the official implementation.

- [x] Repository initialized
- [x] Project scaffold
- [x] First porting plan
- [ ] Analyze official PyTorch implementation module by module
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

## Repository Layout

```text
configs/                 Experiment configuration templates
docs/                    Porting notes and setup documentation
leod_jittor/             Python package
  data/                  Event dataset and dataloader code
  losses/                Detection and assignment losses
  models/                RVT/RNN detector modules
  modules/               LEOD-specific pseudo-label modules
  postprocess/           NMS, TTA, tracking, and filtering
  utils/                 Shared config, logging, and geometry helpers
tests/                   Smoke and unit tests
tools/                   CLI entry points for train/val/predict
```

## Installation

Create a fresh Python environment, then install the dependencies:

```bash
pip install -r requirements.txt
```

Jittor installation can depend on CUDA, compiler, and platform versions. If the
plain `pip install jittor` route does not fit your machine, follow the official
Jittor installation guide first and then install the remaining requirements.

## Quick Smoke Check

The current scaffold can be checked without downloading datasets:

```bash
python tools/train.py --config configs/gen1_supervised.yaml --dry-run
python tools/val.py --config configs/gen1_supervised.yaml --dry-run
python tools/predict.py --config configs/gen1_supervised.yaml --dry-run
```

## Development Roadmap

The first implementation target is a minimal Gen1 supervised validation loop:

1. Load one Gen1 sample and visualize event tensor plus ground-truth boxes.
2. Port the RVT-S/RNN detector forward path to Jittor.
3. Implement checkpoint loading and post-processing.
4. Reproduce supervised validation on Gen1.
5. Add pseudo-label generation, TTA, tracking-based filtering, and soft anchor
   assignment one module at a time.

See [docs/porting_plan.md](docs/porting_plan.md) for the detailed mapping from
the official PyTorch codebase to this Jittor project.

## Citation

Please cite the original LEOD paper if you use this repository:

```bibtex
@inproceedings{wu2024leod,
  title={LEOD: Label-Efficient Object Detection for Event Cameras},
  author={Wu, Ziyi and Gehrig, Mathias and Lyu, Qing and Liu, Xudong and Gilitschenski, Igor},
  booktitle={CVPR},
  year={2024}
}
```

## Acknowledgement

This project follows the ideas and structure of the official LEOD implementation
and its upstream projects, including RVT, SORT, Soft Teacher, and Unbiased
Teacher.

## License

This repository is released under the MIT License. See [LICENSE](LICENSE).
