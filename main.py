#!/usr/bin/env python3
"""Entry point for the make.fun news-image-20261206 bounty.

Copies the pre-built front page (entry.png) to the output directory.
The image itself was composed in-session by build_front.py from the
AI illustration grid poster.png plus the day's verified news text.

Standard library only. No network access. Deterministic: every run
writes the exact same bytes, because it copies a fixed file.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main():
    # The output directory is /output in the grading sandbox; the
    # MAKEFUN_OUTPUT_DIR override exists only for local testing.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    print("wrote %s (%d bytes)" % (dest, os.path.getsize(dest)))


if __name__ == "__main__":
    main()
