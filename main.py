#!/usr/bin/env python3
"""Entry program for news-image-20261128 (b238 numbers variant).

Copies the pre-rendered entry.png (built by gen.py at build time) into the
grader output directory. Standard library only: no network, no PIL here.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise RuntimeError("entry.png missing next to main.py")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    if os.path.getsize(src) != os.path.getsize(dst):
        raise RuntimeError("copy size mismatch: %s vs %s" % (src, dst))
    os.chmod(dst, 0o644)
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))


if __name__ == "__main__":
    main()
