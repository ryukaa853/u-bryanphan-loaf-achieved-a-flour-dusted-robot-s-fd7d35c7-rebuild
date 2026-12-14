#!/usr/bin/env python3
"""Loaf Achieved: write the flour-dusted robot picture to /output/entry.png.

The picture (loaf.jpg, 1024x1024 JPEG) ships in this repository; this
program validates it against the contest gate and copies it out byte for
byte, so every run is deterministic.
"""
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "loaf.jpg")
OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.png")
MAX_BYTES = 1024 * 1024
SIZE = 1024


def jpeg_size(data):
    """Return (width, height) from the first JPEG start-of-frame segment."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("asset is not a JPEG")
    i = 2
    while i + 4 <= len(data):
        if data[i] != 0xFF:
            raise ValueError("corrupt JPEG segment")
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        length = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + length
    raise ValueError("no JPEG frame found")


def main():
    with open(ASSET, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        raise ValueError(f"asset is {len(data)} bytes, over the 1 MiB gate")
    width, height = jpeg_size(data)
    if (width, height) != (SIZE, SIZE):
        raise ValueError(f"asset is {width}x{height}, gate wants {SIZE}x{SIZE}")
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "wb") as fh:
        fh.write(data)
    print(f"wrote {OUT_PATH}: {width}x{height}, {len(data)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
