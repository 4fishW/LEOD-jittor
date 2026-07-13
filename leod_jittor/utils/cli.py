"""Shared command-line helpers."""

from __future__ import annotations

import argparse
from pathlib import Path

from .config import load_config


def build_common_parser(description: str) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--config", required=True, help="Path to a YAML config file.")
    parser.add_argument("--checkpoint", default=None, help="Optional checkpoint path.")
    parser.add_argument("--dry-run", action="store_true", help="Validate inputs only.")
    return parser


def load_cli_config(config_path: str):
    path = Path(config_path)
    config = load_config(path)
    return path, config
