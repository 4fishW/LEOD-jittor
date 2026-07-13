# LEOD Jittor Porting Plan

This document tracks the planned migration from the official PyTorch LEOD
implementation to this Jittor reproduction.

## Guiding Principles

- Port one verified behavior at a time.
- Keep Slurm, PyTorch Lightning, and Hydra-specific control flow out of the
  first Jittor version.
- Prefer small scripts that are easy to run locally before adding distributed
  training support.
- Keep pseudo labels in the same dataset-level format as real labels, matching
  the official LEOD design.
- Add visual checks for data and pseudo labels before trusting metrics.

## Phase 0: Scaffold

Status: in progress.

- [x] Create Python package layout.
- [x] Add CLI placeholders for train, val, and predict.
- [x] Add a Gen1 supervised config template.
- [x] Add module mapping table.
- [ ] Add issue checklist for each porting phase.

## Phase 1: Dataset and Event Tensor

Target: load and inspect Gen1 samples.

- Read preprocessed Gen1/1Mpx event data.
- Reproduce the event tensor layout used by RVT.
- Read bounding boxes and timestamps.
- Add visualization for event tensors and GT boxes.
- Add unit tests for deterministic split handling.

## Phase 2: Detector Forward Path

Target: run Jittor forward inference with RVT-S-style model components.

- Port RVT backbone blocks.
- Port recurrent detector state handling.
- Port detection heads.
- Add shape checks against synthetic inputs.
- Add optional numerical checks against small PyTorch snapshots.

## Phase 3: Validation

Target: evaluate a supervised model on Gen1.

- Implement checkpoint loading.
- Implement bbox decoding and NMS.
- Implement Prophesee/COCO-style evaluation.
- Add `tools/val.py` full path.

## Phase 4: Supervised Training

Target: reproduce the supervised baseline before self-training.

- Implement loss computation.
- Implement optimizer and scheduler.
- Implement checkpoint save/resume.
- Add logging with plain local files first.

## Phase 5: LEOD Modules

Target: add the self-training pipeline.

- Generate pseudo labels on unlabeled event frames.
- Add horizontal flip and temporal flip TTA.
- Add tracking-based pseudo label filtering.
- Add soft anchor assignment.
- Train with real and pseudo labels.
- Repeat pseudo-label/self-training rounds.

## Official-to-Jittor Mapping

| Official LEOD area | Jittor target | Status | Notes |
| --- | --- | --- | --- |
| `data/genx_utils` | `leod_jittor/data` | TODO | Dataset splits, event tensor generation, labels |
| `models` | `leod_jittor/models` | TODO | RVT/RNN detector port |
| `modules` | `leod_jittor/modules` | TODO | Train/val/predict wrappers become lighter Jittor modules |
| `utils/evaluation` | `leod_jittor/utils` | TODO | Metrics and bbox utilities |
| `predict.py` | `tools/predict.py` | TODO | Pseudo label generation |
| `val.py` | `tools/val.py` | TODO | Validation and TTA evaluation |
| `train.py` | `tools/train.py` | TODO | Supervised and self-training loops |
| `config` | `configs` | TODO | Start with explicit YAML templates |
| Slurm/preemption helpers | not ported initially | N/A | Add later only if needed |

## First Milestone Definition

The first milestone is complete when the following command can evaluate a
Jittor checkpoint on Gen1:

```bash
python tools/val.py --config configs/gen1_supervised.yaml --checkpoint path/to/checkpoint.pkl
```

The expected result is not necessarily paper-level mAP at this stage. The goal
is to prove that data loading, model forward, decoding, and evaluation are all
connected.
