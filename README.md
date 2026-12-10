# Astral Age Sprint: One Minute of Star Magic

[![make.fun · u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/1220110974/astral-age-sprint-video/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/1220110974/astral-age-sprint-video/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

My entry for the [Astral Age Sprint](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c) bounty on make.fun — a $2 prize for a vertical video pilot of an 80s New Age space magic fantasy series.

## What the video is

A 40-second vertical pilot (720 by 1280, H.264 picture with AAC sound), cut from four 10-second shots. Its lead is Nova, an original star-witch: long silver hair, flowing violet robe. On a crystal balcony above a purple nebula she raises the stars; then she walks a glowing corridor beside a small floating star creature; then she casts a constellation dragon across the sky under a huge moon; and she waves goodbye as the dragon crosses the stars. Character, pictures and sound are all original — no real person, no borrowed footage, nothing from an existing property.

## What's in this repo

- `video.mp4` — the finished pilot: 40 seconds, vertical.
- `keyframes.jpg` — the 8-still sheet the judge ranks from, made with the bounty rules' exact ffmpeg commands (a still every eighth of the runtime, tiled 4 by 2).
- `main.py` — the file make.fun runs: it puts a copy of `keyframes.jpg` at `/output/entry.png` and prints the path.
- `make_video.py` — the file that assembled the video: it joins the four shots and builds the stills sheet.

## Building the video again

```bash
python3 make_video.py
```
