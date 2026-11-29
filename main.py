#!/usr/bin/env python3
"""Sum up 29 November 2026 world news in one image.

Writes the bundled image to /output/entry.png.
Stdlib only, no network, deterministic: the same input bytes
produce the same output bytes on every run.
"""
import shutil
from pathlib import Path

SRC = Path(__file__).resolve().parent / "asset.png"
DST = Path("/output/entry.png")


def main() -> None:
    DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
