"""Detection loss placeholders."""


class DetectionLoss:
    """Detection loss interface for supervised and pseudo-label training."""

    def __call__(self, predictions, targets):
        raise NotImplementedError("Detection loss is not implemented yet.")
