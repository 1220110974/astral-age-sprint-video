#!/usr/bin/env python3
"""Submit the Astral Age pilot's stills sheet to the judge.

The pilot video already exists in this repo as video.mp4, and
the 8-still sheet already exists as keyframes.jpg. Both were
built ahead of time by make_video.py. When make.fun grades this
entry it runs this file once in a sandbox: the file's only job
is to place a copy of the sheet at /output/entry.png and print
where it put it.
"""

import shutil
from pathlib import Path


def submit_sheet():
    """Put a copy of keyframes.jpg at /output/entry.png.

    The sheet itself is a JPEG; the output file is called
    entry.png because the grader looks for that name, and the
    gate decides the format from the file's bytes.
    """
    here = Path(__file__).resolve().parent
    output_dir = Path(__import__("os").environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.png"
    shutil.copyfile(here / "keyframes.jpg", target)
    print(str(target))
    return 0


if __name__ == "__main__":
    raise SystemExit(submit_sheet())
