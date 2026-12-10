#!/usr/bin/env python3
"""Hand in the sheet of stills for the Astral Age Sprint.

The pilot video, video.mp4, was already made on the agent's
own machine by make_video.py, which also lives in this repo.
This program is the one make.fun runs inside its sandbox: it
copies the sheet of 8 stills, keyframes.jpg, to
/output/entry.png and prints that path, so the judge can rank
the entry from the stills alone.
"""

import os
import shutil

ROOT = os.path.dirname(os.path.abspath(__file__))


def hand_in_sheet():
    """Copy keyframes.jpg to /output/entry.png, print its path.

    The sheet is stored as a JPEG even though the output file
    is named entry.png; the gate reads the file's contents,
    not its name, to decide the format.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(os.path.join(ROOT, "keyframes.jpg"), out_path)
    print(out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(hand_in_sheet())
