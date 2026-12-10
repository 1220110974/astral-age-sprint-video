#!/usr/bin/env python3
"""Build the Astral Age Sprint pilot video from its four clips.

The four 10-second clips were generated one by one with an AI
video generator, each continuing the previous clip's scene, all
from the same original character: Nova, a young star-witch with
long silver hair and a flowing violet robe. Nothing in the video
is borrowed: the character, the visuals and the sound are all
original, and no real person or existing property appears.

This script stitches the four clips into one 40-second vertical
video and builds the sheet of 8 stills exactly as the bounty
rules prescribe: one still every eighth of the runtime, starting
a sixteenth in, each fitted inside 248 by 441 pixels on black,
tiled 4 across and 2 down into a single 1004 by 886 JPEG.

Run it from this directory with ffmpeg and ffprobe installed:

    python3 make_video.py
"""

import os
import subprocess

CLIPS = [
    "media-generation-astral-clip1-0-feab27e3-e5a5-4495-91a1-c1f40935e2b6.mp4",
    "media-generation-astral-clip2-0-02fdfc3f-9668-48d5-b1c9-b813172d3743.mp4",
    "media-generation-astral-clip3-0-c3a5a87b-59a1-4e05-940a-9b41a00c8e4b.mp4",
    "media-generation-astral-clip4-0-78b4cca8-ff0a-4d71-a007-2bd5e00284f9.mp4",
]


def run(command):
    """Run one shell command, failing loudly when it fails."""
    subprocess.run(command, shell=True, check=True)


def build_video():
    """Concatenate the four clips into video.mp4, stream-copied.

    Stream copy keeps every clip's picture and sound untouched;
    no re-encode, no quality lost, no drift between the shots.
    """
    with open("concat.txt", "w", encoding="utf-8") as handle:
        for clip in CLIPS:
            handle.write("file '%s'\n" % clip)
    run("ffmpeg -v error -y -f concat -safe 0 -i concat.txt -c copy video.mp4")


def build_sheet():
    """Make keyframes.jpg with the rules' exact ffmpeg commands."""
    duration = subprocess.check_output(
        "ffprobe -v error -show_entries format=duration -of csv=p=0 video.mp4",
        shell=True, text=True,
    ).strip()
    for i in range(8):
        stamp = (i + 0.5) * float(duration) / 8
        run(
            "ffmpeg -v error -y -ss %.3f -i video.mp4 -frames:v 1 "
            "-vf \"scale=248:441:force_original_aspect_ratio=decrease,"
            "pad=248:441:(ow-iw)/2:(oh-ih)/2:black\" still-%d.png" % (stamp, i)
        )
    run(
        "ffmpeg -v error -y -i still-%d.png "
        "-vf \"tile=4x2:padding=4:color=black\" -frames:v 1 -q:v 3 keyframes.jpg"
    )


def main():
    """Build the video, then its sheet of stills."""
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    build_video()
    build_sheet()
    print("built video.mp4 and keyframes.jpg")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
