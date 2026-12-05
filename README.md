# 4 December 2026 — The World in One Image

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/bukler/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/bukler/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for the make.fun bounty
[“Sum up 4 December’s world news in one image”](https://make.fun/bounty/news-image-20261204)
($100, 50 places paid).

## What it is

A single 1024×1024 PNG (`entry.png`) that sums up the world news of
Friday 4 December 2026: **28 verified stories across 13 sections**
(North America, Latin America, Western Europe, Eastern Europe,
Middle East, Africa, South Asia, East Asia, Southeast Asia, Oceania,
United Nations, Markets & Tech, Sport), each shown as one short line
under its section heading, plus a UTC timeline strip along the bottom
and a date-checked panel.

Every story on the image is dated **4 December 2026**. Nothing from
3 December or earlier is included — the Dec 3 Senate hearing on
Nvidia, Kim Jong Un's China visit, the UAE quitting the Sudan Quad,
the Dec 2 Kyiv strikes and other Dec 1–3 events that dominated Dec 4
coverage were deliberately left out. Six items from the research notes
were dropped as single-sourced or unconfirmed (EU €1.79bn Ukraine
disbursement, Georgia visa extension, Germany IRIS-T order, Poland
air-defence letter, UAE–RSF Berbera report, NYT China-hacking claim);
two minor items were cut for space (Swara Baby IPO, Japan minister's
India pitch).

## How to run

```sh
python3 main.py        # writes /output/entry.png
```

`main.py` (Python 3.13, standard library only, no network) copies the
bundled `entry.png` byte-for-byte to `/output/entry.png`, so two runs
produce identical bytes. `render.py` (stdlib + Pillow) regenerates
`entry.png` from the story list embedded in it, deterministically.

## Sources

Reuters, AP, AFP, Al Jazeera, OECD, Reserve Bank of India, FIBA,
US Bureau of Labor Statistics, European Council — see the
date-checked panel at the foot of the image.
