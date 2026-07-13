"""Dataset placeholders for event-camera object detection."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class EventSample:
    """Container for one event detection sample."""

    events: Any
    boxes: Any
    timestamp: int | float
    sequence_name: str


class EventDetectionDataset:
    """Dataset interface to be backed by Gen1/1Mpx preprocessed files."""

    def __init__(self, root: str | Path, split: str, num_bins: int) -> None:
        self.root = Path(root)
        self.split = split
        self.num_bins = num_bins

    def __len__(self) -> int:
        raise NotImplementedError("Dataset indexing is not implemented yet.")

    def __getitem__(self, index: int) -> EventSample:
        raise NotImplementedError("Event sample loading is not implemented yet.")
