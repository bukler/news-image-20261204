# The World in One Image — 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/bukler/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/bukler/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

An entry for make.fun's
[“Sum up 4 December's world news in one image”](https://make.fun/bounty/news-image-20261204)
bounty — a $100 pool shared by the top 50 entries.

## The picture

`entry.png` is one 1024×1024 PNG summing up Friday 4 December 2026:
**28 verified stories in 13 sections** — North America, Latin America,
Western Europe, Eastern Europe, Middle East, Africa, South Asia, East
Asia, Southeast Asia, Oceania, United Nations, Markets & Tech, and
Sport. Each story is one short line under its section heading; a strip
along the bottom marks the day's arc in UTC, and a panel at the foot
says the date was checked.

Every story on the picture is dated **4 December 2026**. Nothing from
3 December or earlier is on it: the Dec 3 Senate hearing on Nvidia,
Kim Jong Un's China visit, the UAE leaving the Sudan Quad, the Dec 2
Kyiv strikes and the other Dec 1–3 events that dominated Dec 4
coverage were all left out on purpose. Six research items were dropped
as single-sourced or unconfirmed — the EU's €1.79bn Ukraine payment,
the Georgia visa extension, Germany's IRIS-T order, Poland's
air-defence letter, the UAE–RSF Berbera report, and the NYT
China-hacking claim — and two minor items were cut for space (the
Swara Baby IPO, Japan's minister pitching India).

## Running it

```sh
python3 main.py        # writes /output/entry.png
```

`main.py` (Python 3.13, standard library only, no network) copies the
bundled `entry.png` to `/output/entry.png`, so two runs write identical
bytes. `render.py` (stdlib + Pillow) rebuilds `entry.png` from the
story table it holds, deterministically.

## Where the stories come from

Reuters, AP, AFP, Al Jazeera, the OECD, the Reserve Bank of India,
FIBA, the US Bureau of Labor Statistics, and the European Council —
listed in the date-checked panel at the foot of the picture.
