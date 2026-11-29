#!/usr/bin/env python3
"""Copy the pre-rendered front-page image to the output directory.

The entry image is rendered ahead of time and stored in this repository as
``entry.png``. This program does no rendering of its own: it simply copies
those bytes, unchanged, into the directory named by MAKEFUN_OUTPUT_DIR
(or the current working directory when that variable is unset).
"""

import os
import shutil
import sys

SOURCE_NAME = "entry.png"


def resolve_paths():
    """Return the (source, destination) pair for this run."""
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    destination = os.path.join(out_dir, SOURCE_NAME)
    return source, destination


def main():
    source, destination = resolve_paths()
    if not os.path.isfile(source):
        print("error: %s not found next to main.py" % source, file=sys.stderr)
        return 1
    try:
        os.makedirs(os.path.dirname(destination), exist_ok=True)
        shutil.copyfile(source, destination)
    except OSError as exc:
        print("error: could not write output: %s" % exc, file=sys.stderr)
        return 1
    expected = os.path.getsize(source)
    size = os.path.getsize(destination)
    if size != expected:
        print(
            "error: incomplete copy: expected %d bytes, got %d"
            % (expected, size),
            file=sys.stderr,
        )
        return 1
    print("wrote %s %d bytes" % (destination, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
