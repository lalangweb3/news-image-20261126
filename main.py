#!/usr/bin/env python3
"""news-image-20261126 — make.fun entry.

Copies the pre-rendered editorial image ``entry.png`` (stored next to this
script) to the output directory as ``entry.png``.

Pure standard library, no network access. Deterministic: the output is a
byte-for-byte copy of the source image, so repeated runs always produce
identical bytes.

Usage:
    python3 main.py

Environment:
    OUTPUT_DIR  Destination directory (default: /output).
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"
DEFAULT_OUTPUT_DIR = "/output"


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / SOURCE_NAME

    if not source.is_file():
        print(f"error: source image not found: {source}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("OUTPUT_DIR") or DEFAULT_OUTPUT_DIR)
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / OUTPUT_NAME

    shutil.copyfile(source, destination)

    # Sanity check: the copy must be byte-identical to the source.
    if destination.stat().st_size != source.stat().st_size:
        print("error: output size differs from source", file=sys.stderr)
        return 1

    digest = hashlib.sha256(destination.read_bytes()).hexdigest()
    print(f"wrote {destination} (sha256={digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
