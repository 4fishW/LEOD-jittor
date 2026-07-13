#!/usr/bin/env python
"""Training entry point for the Jittor LEOD port."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from leod_jittor.utils.cli import build_common_parser, load_cli_config


def main() -> None:
    parser = build_common_parser("Train LEOD-jittor.")
    args = parser.parse_args()
    config_path, config = load_cli_config(args.config)

    if args.dry_run:
        print(f"Loaded config: {config_path}")
        print(f"Experiment: {config.get('experiment', {}).get('name', 'unnamed')}")
        return

    raise NotImplementedError("Training loop is not implemented yet.")


if __name__ == "__main__":
    main()
