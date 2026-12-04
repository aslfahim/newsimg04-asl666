#!/usr/bin/env python3
"""Entry program for news-image-20261204 (@asl666).

Copies the pre-rendered entry.png shipped in this repository into the
output directory named by MAKEFUN_OUTPUT_DIR. Standard library only:
no third-party imports, no network, deterministic output.
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
MAX_DIM = 1024


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        print("image larger than 1024x1024", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print("image larger than 1 MiB", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(dest, "wb") as fh:
        fh.write(data)
    with open(dest, "rb") as fh:
        copied = fh.read()
    if hashlib.sha256(copied).hexdigest() != hashlib.sha256(data).hexdigest():
        print("copied file does not match source", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, %dx%d, sha256 %s)"
          % (dest, len(data), width, height,
             hashlib.sha256(data).hexdigest()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
