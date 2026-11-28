#!/usr/bin/env python3
"""Copy the pre-rendered news poster to the output directory.

The image for Saturday 28 November 2026 was rendered beforehand and is
shipped in this repository as entry.png. This program only copies it to
the output directory: standard library only, no network, no drawing.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"


def main():
    if not SRC.is_file():
        raise FileNotFoundError(f"missing pre-rendered image: {SRC}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(SRC, dest)
    if dest.stat().st_size != SRC.stat().st_size:
        raise RuntimeError("copied image size does not match entry.png")


if __name__ == "__main__":
    main()
