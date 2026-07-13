"""Pseudo-label generation placeholder."""


class PseudoLabeler:
    """Generate and filter pseudo labels for unlabeled event frames."""

    def __init__(self, model, confidence_threshold: float) -> None:
        self.model = model
        self.confidence_threshold = confidence_threshold

    def predict_sequence(self, sequence):
        raise NotImplementedError("Pseudo-label generation is not implemented yet.")
