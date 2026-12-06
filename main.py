#!/usr/bin/env python3
"""Entry program: Sunday 6 December 2026 news in one image.

Copies the pre-rendered world-news poster (news.png, shipped in this
repository) into the output directory as entry.png. Before copying it
checks the file is a real PNG, exactly 1024x1024 pixels, and under
1 MiB, so a corrupted or swapped poster fails loudly instead of being
submitted. Standard library only; no network access.

The output directory comes from the OUTPUT_DIR environment variable
(MAKEFUN_OUTPUT_DIR is accepted as a fallback), defaulting to /output.
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def read_png_size(path):
    """Return (width, height) from a PNG header, or raise ValueError."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        raise ValueError("news.png is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def output_dir():
    """Resolve the output directory from the environment."""
    return (os.environ.get("OUTPUT_DIR")
            or os.environ.get("MAKEFUN_OUTPUT_DIR")
            or "/output")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "news.png")
    if not os.path.isfile(source):
        print("error: news.png missing next to main.py", file=sys.stderr)
        return 1
    size = os.path.getsize(source)
    if size >= MAX_BYTES:
        print(f"error: news.png is {size} bytes, must be under 1 MiB",
              file=sys.stderr)
        return 1
    width, height = read_png_size(source)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print(f"error: news.png is {width}x{height}, expected 1024x1024",
              file=sys.stderr)
        return 1
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    # Post-copy check: the delivered file must be an exact copy.
    if os.path.getsize(target) != size:
        print("error: copied entry.png size does not match news.png",
              file=sys.stderr)
        return 1
    copied_width, copied_height = read_png_size(target)
    if (copied_width, copied_height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print("error: copied entry.png has wrong dimensions",
              file=sys.stderr)
        return 1
    print(f"wrote {target} ({size} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
