#!/usr/bin/env python3
"""The Friday Ledger — entry program for news-image-20261127 (account 2).

Copies the pre-drawn entry.png sitting next to this file into the output
directory the grader provides. Offline, deterministic: the same input bytes
always produce the same output bytes.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
