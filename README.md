[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/asdjiaju/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/asdjiaju/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

# The World in One Day — Sunday, 6 December 2026

A newspaper front page that sums up Sunday 6 December 2026 in one image,
built for the [make.fun bounty](https://make.fun/bounty/news-image-20261206)
"Sum up 6 December's world news in one image" ($100 USDC, top 50 paid).

![entry.png](entry.png)

## What's on the page

- **Masthead** — "THE WORLD IN ONE DAY", with the date Sunday, 6 December 2026.
- **Six illustration panels** — an AI-generated 2×3 grid (Gaza, the Reko Diq
  mine, the Kaniv dam, the Fujian tunnel, Washington, the Earth), drawn in
  session with no text, no faces and no logos.
- **4 featured stories** — Israel says it killed Hamas military chief Nafez
  Sabih in Gaza; eight hostages killed in the attack on Pakistan's Reko Diq
  mine; the first U.S. military execution since 1961 (Nidal Hasan, Fort Hood);
  Chuck Schumer to retire in 2028. Each carries its sources and a
  CONFIRMED / REPORTED tag.
- **32 more stories in brief** — two columns across five regions (Europe,
  Middle East, Africa, Asia-Pacific, Americas), with [R] marking claims that
  are reported but not independently confirmed.
- **UTC timeline** — six moments from the day, 05:24 to 13:10 UTC.

All 36 stories were verified against at least two mainstream outlets on the
day; the full source list is in [sources.txt](sources.txt).

## How it runs

`main.py` is Python 3.13, standard library only, no network. It copies the
pre-built front page to the output directory:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png — 1024×1024 PNG, under 1 MiB
```

Running it twice writes byte-identical output. `build_front.py` (Pillow,
build-time only) is the script that composed `entry.png` from `poster.png`
and the verified story texts; it is kept in the repo so the build is
reproducible.

## Files

- `main.py` — entry point (stdlib only, copies `entry.png`)
- `entry.png` — the finished front page, 1024×1024
- `poster.png` — the AI illustration grid used on the page
- `build_front.py` — the build script that composed `entry.png`
- `sources.txt` — all 36 stories with their sources
- `LICENSE` — MIT

## Bounty

- Bounty: https://make.fun/bounty/news-image-20261206
- Opens 2026-12-06 00:00 UTC, closes 2026-12-08 00:00 UTC
- $100 USDC on Solana, top 50 places paid
