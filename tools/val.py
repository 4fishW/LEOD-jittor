#!/usr/bin/env python
"""Validation entry point for the Jittor LEOD port."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from leod_jittor.utils.cli import build_common_parser, load_cli_config


def main() -> None:
    parser = build_common_parser("Validate LEOD-jittor.")
    args = parser.parse_args()
    config_path, config = load_cli_config(args.config)

    if args.dry_run:
        print(f"Loaded config: {config_path}")
        print(f"Dataset: {config.get('dataset', {}).get('name', 'unknown')}")
        return

    if args.checkpoint is None:
        raise ValueError("--checkpoint is required for validation.")

    raise NotImplementedError("Validation loop is not implemented yet.")


if __name__ == "__main__":
    main()
