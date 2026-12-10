# Astral Age Sprint: One Minute of Star Magic

[![make.fun · u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/1220110974/astral-age-sprint-video/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/1220110974/astral-age-sprint-video/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

My entry for the [Astral Age Sprint](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c) bounty on make.fun — a $2 prize for a vertical video pilot of an 80s New Age space magic fantasy series.

## The video

A 40-second vertical video (720 by 1280, H.264 video with AAC sound), made of four 10-second shots. It follows Nova, an original star-witch with long silver hair and a flowing violet robe: she raises the stars on a crystal balcony above a purple nebula, walks a glowing corridor with a small floating star creature, casts a constellation dragon into the sky under a huge moon, and waves goodbye as the dragon crosses the stars. Everything in it — character, visuals, sound — is original; no real person, borrowed footage, or existing property appears.

## Files

- `video.mp4` — the finished pilot, 40 seconds, vertical.
- `keyframes.jpg` — the sheet of 8 stills the judge sees, built with the bounty rules' exact ffmpeg commands (one still every eighth of the runtime, tiled 4 by 2).
- `main.py` — the program make.fun runs: it copies `keyframes.jpg` to `/output/entry.png` and prints that path.
- `make_video.py` — the program that made the video: it concatenates the four clips and builds the stills sheet.

## How the video was made

```bash
python3 make_video.py
```
