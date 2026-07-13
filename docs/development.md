# Development Notes

## Local Checks

Run the scaffold smoke checks:

```bash
python tools/train.py --config configs/gen1_supervised.yaml --dry-run
python tools/val.py --config configs/gen1_supervised.yaml --dry-run
python tools/predict.py --config configs/gen1_supervised.yaml --dry-run
pytest
```

## Implementation Order

1. Implement `leod_jittor/data` until a single Gen1 sample can be visualized.
2. Implement `leod_jittor/models` until synthetic forward inference works.
3. Implement `leod_jittor/postprocess` until decoded boxes are stable.
4. Implement validation metrics.
5. Implement supervised training.
6. Add pseudo-label generation and self-training.

## Compatibility Notes

The official LEOD repository uses PyTorch Lightning, Hydra, and Slurm-specific
checkpoint behavior. The first Jittor version should keep these concerns outside
the core code path. Configuration can be migrated to a richer system later after
the model and data behavior are verified.
