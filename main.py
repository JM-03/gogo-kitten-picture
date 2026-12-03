#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entry program.

Writes the AI-generated kitten picture to /output/entry.png.

The picture is shipped in this repository as kitten.jpg (a 1024x1024
JPEG, 174,933 bytes): a fluffy cream kitten with huge amber eyes
peeking out of a knitted blanket nest, warm fairy-light bokeh behind
it. This program copies it byte for byte to the output path, so both
graded runs produce byte-identical output: no randomness, no clock,
no network and no environment dependence anywhere in the run.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "kitten.jpg"
# sha256 of kitten.jpg, so the program refuses to hand in a
# corrupted or swapped picture instead of the verified one.
SOURCE_SHA256 = "03416dec0a485023cdaecb111a09f97022c3c5888f79dc3404f31e2ebe0748bd"


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(SOURCE, dest)
    if _sha256(dest) != SOURCE_SHA256:
        print("error: entry.png does not match the verified picture", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({dest.stat().st_size} bytes, sha256 verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
