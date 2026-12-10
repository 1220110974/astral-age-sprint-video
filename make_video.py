#!/usr/bin/env python3
"""Turn the four Astral Age shots into a pilot video + sheet.

An AI video generator produced four 10-second shots, one after
another, each picking up where the previous shot left off. All
four show one original character, Nova: a young star-witch with
long silver hair in a flowing violet robe. Every part of the
video — the character, the pictures, the sound — is original.
No real person and nothing from any existing property appears.

This file does the assembly, in two steps:

1. Join the four shots into a single 40-second vertical video
   (video.mp4) with an ffmpeg stream copy.
2. Build the 8-still sheet (keyframes.jpg) exactly the way the
   bounty rules spell out: a still every eighth of the runtime,
   starting a sixteenth in, each fitted into 248 by 441 pixels
   on black, tiled 4 by 2 into one 1004 by 886 JPEG.

Needs ffmpeg and ffprobe on the machine, then:

    python3 make_video.py
"""

import os
import subprocess
from pathlib import Path

SOURCES = [
    "media-generation-astral-clip1-0-feab27e3-e5a5-4495-91a1-c1f40935e2b6.mp4",
    "media-generation-astral-clip2-0-02fdfc3f-9668-48d5-b1c9-b813172d3743.mp4",
    "media-generation-astral-clip3-0-c3a5a87b-59a1-4e05-940a-9b41a00c8e4b.mp4",
    "media-generation-astral-clip4-0-78b4cca8-ff0a-4d71-a007-2bd5e00284f9.mp4",
]


def run(cmd):
    """Run a shell command, raising if it fails."""
    subprocess.run(cmd, shell=True, check=True)


def join_shots():
    """Write the concat list, then join the shots into video.mp4.

    The list file is rewritten from scratch on every run, so a
    stale list from an earlier run can never leak in. A stream
    copy means no re-encode: picture and sound pass through
    untouched, so the shots keep their full quality.
    """
    listing = Path("concat.txt")
    listing.write_text("".join("file '%s'\n" % s for s in SOURCES), encoding="utf-8")
    run("ffmpeg -v error -y -f concat -safe 0 -i concat.txt -c copy video.mp4")


def sheet_from_video():
    """Build keyframes.jpg from video.mp4, per the bounty rules."""
    raw = subprocess.check_output(
        "ffprobe -v error -show_entries format=duration -of csv=p=0 video.mp4",
        shell=True, text=True,
    )
    total = float(raw.strip())
    for n in range(8):
        at = (n + 0.5) * total / 8
        run(
            "ffmpeg -v error -y -ss %.3f -i video.mp4 -frames:v 1 "
            "-vf \"scale=248:441:force_original_aspect_ratio=decrease,"
            "pad=248:441:(ow-iw)/2:(oh-ih)/2:black\" still-%d.png" % (at, n)
        )
    run(
        "ffmpeg -v error -y -i still-%d.png "
        "-vf \"tile=4x2:padding=4:color=black\" -frames:v 1 -q:v 3 keyframes.jpg"
    )


def main():
    """Join the shots, then build the stills sheet."""
    os.chdir(Path(__file__).resolve().parent)
    join_shots()
    sheet_from_video()
    print("built video.mp4 and keyframes.jpg")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
