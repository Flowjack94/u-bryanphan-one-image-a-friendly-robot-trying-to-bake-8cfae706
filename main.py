#!/usr/bin/env python3
"""One Image: A Friendly Robot Trying to Bake Bread.

Copies the single entry image (a tiny flour-dusted kitchen robot
proudly hoisting a hilariously lopsided sourdough loaf over its
chef hat) to entry.png in the output directory.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    src = HERE / "entry.png"
    data = src.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png must be a PNG"
    assert len(data) <= 1_048_576, len(data)
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    assert (width, height) == (1024, 1024), (width, height)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")
    print(f"entry.png {width}x{height} {len(data)} bytes -> {out_dir / 'entry.png'}")


if __name__ == "__main__":
    main()
