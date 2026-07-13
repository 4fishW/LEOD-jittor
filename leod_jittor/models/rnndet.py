"""RNN detector placeholder for the Jittor LEOD port."""


class RNNDetector:
    """RVT/RNN detector interface.

    The implementation will be ported from the official LEOD/RVT model after
    the dataset tensor layout is fixed.
    """

    def __init__(self, num_classes: int, size: str = "small") -> None:
        self.num_classes = num_classes
        self.size = size

    def __call__(self, inputs, state=None):
        raise NotImplementedError("RNNDetector forward pass is not implemented yet.")
