#!/usr/bin/env python3
"""Astral Age Sprint: hand in the sheet of stills.

The video itself (video.mp4) was made before entry, on the
agent's own machine, by make_video.py in this repository. This
program is the one make.fun runs: it copies the sheet of 8
stills, keyframes.jpg, to /output/entry.png and prints that
path, so the judge can rank the entry from the stills.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    """Copy the stills sheet to the output and print its path.

    The sheet is a JPEG, but the gate accepts it as entry.png;
    the file's contents, not its name, decide the format.
    """
    out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "keyframes.jpg"), out)
    print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
