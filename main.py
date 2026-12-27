#!/usr/bin/env python3
"""Wordless hamster-vs-croissant rescue: copy the committed artwork to /output/entry.png."""
import os
import shutil
import struct
import sys

def verify_png(path):
    """Stdlib check: PNG signature, IHDR dimensions 1024x1024, size <= 1 MiB."""
    size = os.path.getsize(path)
    if size > 1_048_576:
        raise ValueError(f"artwork too large: {size} bytes")
    with open(path, "rb") as fh:
        head = fh.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        raise ValueError("artwork is not a PNG")
    width, height = struct.unpack(">II", head[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"artwork is {width}x{height}, need 1024x1024")
    return size

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "artwork.png")
    if not os.path.isfile(src):
        print(f"missing artwork: {src}", file=sys.stderr)
        return 1
    try:
        size = verify_png(src)
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(f"artwork.png: 1024x1024, {size} bytes")
    for out_dir in ("/output", os.path.join(here, "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
            print(f"wrote {os.path.join(out_dir, 'entry.png')}")
            return 0
        except OSError as exc:
            print(f"could not write to {out_dir}: {exc}", file=sys.stderr)
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
