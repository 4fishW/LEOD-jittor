#!/usr/bin/env python
"""Pseudo-label prediction entry point for the Jittor LEOD port."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from leod_jittor.utils.cli import build_common_parser, load_cli_config


def main() -> None:
    parser = build_common_parser("Generate LEOD pseudo labels.")
    parser.add_argument("--save-dir", default=None, help="Directory for pseudo labels.")
    args = parser.parse_args()
    config_path, config = load_cli_config(args.config)

    if args.dry_run:
        print(f"Loaded config: {config_path}")
        print(f"Pseudo-label TTA: {config.get('pseudo_label', {}).get('tta', False)}")
        return

    if args.checkpoint is None:
        raise ValueError("--checkpoint is required for pseudo-label generation.")
    if args.save_dir is None:
        raise ValueError("--save-dir is required for pseudo-label generation.")

    raise NotImplementedError("Pseudo-label generation is not implemented yet.")


if __name__ == "__main__":
    main()
