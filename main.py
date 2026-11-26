#!/usr/bin/env python3
"""Entry point for the 'Sum up 25 November' make.fun entry.

The front page itself (entry.png) is committed beside this file; it was
typeset locally with build_image_25.py. This runner uses only the
standard library: it verifies the PNG is intact and writes it to the
harness output path, byte for byte, so repeated runs are identical.
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUT = os.path.join(OUT_DIR, "entry.png")
EXPECTED_SHA256 = "06c17af9f0ec6c0d3f3171967690c9d1445fa0b87137ee489233030727c7bc24"


def png_size(path):
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    if not os.path.isfile(SRC):
        print("entry.png missing beside main.py", file=sys.stderr)
        return 1
    digest = hashlib.sha256()
    with open(SRC, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    got = digest.hexdigest()
    if EXPECTED_SHA256 != "__SHA256__" and got != EXPECTED_SHA256:
        print("entry.png hash mismatch: %s" % got, file=sys.stderr)
        return 1
    width, height = png_size(SRC)
    if (width, height) != (1024, 1024):
        print("unexpected size %sx%s" % (width, height), file=sys.stderr)
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    print("wrote %s (%dx%d, sha256 %s)" % (OUT, width, height, got))
    return 0


if __name__ == "__main__":
    sys.exit(main())
