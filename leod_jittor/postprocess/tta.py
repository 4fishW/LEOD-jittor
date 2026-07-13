"""Test-time augmentation placeholders."""


def apply_tta(model, batch, *, horizontal_flip: bool = True, temporal_flip: bool = True):
    """Apply LEOD test-time augmentation and merge predictions."""

    raise NotImplementedError("TTA inference is not implemented yet.")
