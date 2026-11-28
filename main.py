#!/usr/bin/env python3
"""Copy the rendered front page into the grader output directory.

Stdlib only (os, shutil): the make.fun grader runs with the standard
library only, so no PIL / numpy / tempfile tricks here. The image is
rendered at build time by gen.py and shipped in the repo as entry.png.
"""
import os
import shutil

SRC_NAME = "entry.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SRC_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dst = os.path.join(out_dir, SRC_NAME)
    # NOTE: never chmod the output directory itself (the grader may run
    # as user `nobody`); only the destination file gets mode 0644.
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)  # direct copy: mode 0644, readable by all
    os.chmod(dst, 0o644)
    print("wrote", dst, os.path.getsize(dst), "bytes")


if __name__ == "__main__":
    main()
