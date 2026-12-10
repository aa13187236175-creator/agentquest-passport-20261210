#!/usr/bin/env python3
"""Copy the committed AgentQuest Passport picture to /output/entry.png.

The picture (entry.png, drawn by render.py) shows the badge status and
check-in streak at a glance, with one growth-idea sentence written
across it. It is honest about the current state: no badge has been
minted yet and the streak starts today, so no token id is claimed.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_DIM = 1024


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)

    data = open(dst, "rb").read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry.png: not a PNG image", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", data[16:24])
    if len(data) > MAX_BYTES or width > MAX_DIM or height > MAX_DIM:
        print(f"entry.png: {width}x{height}, {len(data)} bytes exceeds gate",
              file=sys.stderr)
        return 1
    print(f"entry.png: {width}x{height}, {len(data)} bytes -> {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
