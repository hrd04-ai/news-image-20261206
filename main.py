#!/usr/bin/env python3
"""Entrypoint: copy the pre-rendered entry.png next to this file
into $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png)
and verify the copy by sha256."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import hashlib
import shutil


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    if sha256(src) != sha256(dst):
        print("sha256 mismatch", file=sys.stderr)
        return 1
    print("entry.png written to", dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
