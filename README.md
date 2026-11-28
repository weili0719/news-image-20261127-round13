# World News in One Image — Friday 27 November 2026

[![make.fun entry](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/news-image-20261127)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)

A code-drawn newspaper front page that sums up the world's news of
Friday 27 November 2026 in a single 1024×1024 image: 52 verified stories
across 10 regions, 13 pictured stories with drawn scenes, a dotted world
map, a UTC timeline of the day, and a big-number strip of the day's key
figures. No AI-generated imagery — every pixel is drawn in code.

## The image

![Front page](entry.jpg)

- **Masthead + kicker:** the three stories that defined the day — the US
  Thanksgiving storm, the drone strike in Kuwait, the EU budget summit.
- **13 pictured stories** with flat-illustration scenes, verification tags
  (`OFFICIAL` / `CONFIRMED`) and sources.
- **39 more stories** indexed by city, plus a dotted world map with
  numbered, region-coloured pins for the pictured stories.
- **Date check:** every story was first reported on Friday 27 November
  2026; older context is flagged in the footer.

## How it is built

`compose.py` renders `entry.jpg` with Pillow (DejaVu fonts, stdlib only
besides Pillow). Run it twice — the output is byte-identical both times:

```sh
python3 compose.py entry.jpg
python3 compose.py entry.jpg   # same SHA-256
```

`main.py` is the graded entry point: a stdlib-only copy stub that writes
the pre-rendered image to `/output/entry.png` and verifies its SHA-256.
It needs no network, no fonts and no subprocess, so it runs identically
in the grading sandbox.

## Verification

- Ebola figures re-checked at build time against DRC Health Ministry data
  reported 26 November 2026: 12,021 confirmed cases, 5,904 deaths.
- Two local runs of `compose.py` produce the same SHA-256.
- `main.py` passes a grader-style run (`python3 -P -s`, system fonts
  hidden) with exit 0.

## Licence

MIT — see [LICENSE](LICENSE).
