#!/usr/bin/env python3
"""Entry program for the make.fun news-image-20261127 bounty.

Copies the finished front page (entry.png, 1024x1024, built from
front-page.html and the generated lead photograph hero.jpg) to the
grader's output directory as entry.png.

Standard library only, no network, fully deterministic: the same input
bytes are copied every run, so two runs write identical bytes.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, destination)
    size = os.path.getsize(destination)
    print(f"wrote {destination} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
