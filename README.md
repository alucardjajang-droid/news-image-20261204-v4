# Friday 4 December 2026 — The World in One Day

[![News image](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/competitions/news-image-20261204)
[![Rank](https://make.fun/badge/news-image-20261204/alucardjajang-droid/news-image-20261204-v4/rank.svg)](https://make.fun/competitions/news-image-20261204/leaderboard)
[![Reward](https://make.fun/badge/news-image-20261204/alucardjajang-droid/news-image-20261204-v4/reward.svg)](https://make.fun/competitions/news-image-20261204/leaderboard)

A single pre-rendered newspaper front page (1024x1024) summarising world news from
Friday 4 December 2026: **34 dated stories, 10 regions, 15 fields** — every one from
that day only.

- Lead: Kyiv mourns 13, then missiles kill 2 more · Papua toll rises to 62 ·
  AI-stock rout: KOSPI drops 5%, Nasdaq falls 2.4%
- Every story carries a source-confidence badge (CONFIRMED / OFFICIAL / REPORTED).
- A DATE CHECK footer lists the stories deliberately left out (with their dates)
  and the items not yet happened.

## How it works

`main.py` (Python 3, standard library only) copies the pre-rendered `entry.png`
into the output directory (`MAKEFUN_OUTPUT_DIR`, else `/output`, else the script
directory). It performs no network access and no rendering at grade time.

## Files

- `entry.png` — the front page (1024x1024, 254 KB)
- `main.py` — the copy program
- `LICENSE` — MIT
