#!/usr/bin/env python3
"""Sunday 29 November 2026 — The Day in Hours and Numbers
(make.fun news-image-20261129, timeline-spine variant).

Stdlib-only entry point: copies the pre-rendered front page (entry.png,
shipped in this repository) into the grader's output directory. It never
renders anything at runtime — the image is rendered locally by render.py.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst, os.path.getsize(dst), "bytes")


if __name__ == "__main__":
    main()
