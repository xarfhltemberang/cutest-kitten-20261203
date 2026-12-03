#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown entry.

Ships a pre-rendered AI-generated kitten picture (kitten.jpg, 1024x1024
JPEG) and copies it to /output/entry.png, which the gate accepts as a
whole PNG or JPEG of at most 1 MiB at 1024 by 1024 pixels.
Standard library only: no Pillow needed in the grader.
"""

import os
import shutil
from pathlib import Path


def output_dir() -> Path:
    """Return the directory the entry image must be written to."""
    override = os.environ.get("OUTPUT_DIR")
    if override:
        return Path(override)
    return Path("/output")


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "kitten.jpg"
    if not source.is_file():
        raise SystemExit(f"missing shipped image: {source}")
    if source.stat().st_size > 1_048_576:
        raise SystemExit("shipped image exceeds the 1 MiB gate")
    dest_dir = output_dir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    shutil.copyfile(source, dest)
    print(f"wrote {dest} ({dest.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
