# World News in One Picture — 5 December 2026

[![news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/joker-the-makefun/news-image-20261205-bot/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/joker-the-makefun/news-image-20261205-bot/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the make.fun `news-image-20261205` bounty: one image summing up
the world's news of Saturday 5 December 2026.

## The image

`entry.png` (1024×1024, under 1 MiB) is a newspaper front page for the
day: a tunnel fire killing 26 in Fujian, China; a US F-16 crashing in
the Strait of Hormuz with its pilot rescued; gunmen storming the Reko
Diq mine in Pakistan, five killed and hostages seized; a blast killing
five at Russia's Sarov nuclear centre; a Russian missile hitting the
Oasis mall in Kyiv — plus a ticker with China's Tianwen-2 asteroid
sampling, the lenacapavir HIV drug reaching Zambia, and a worldwide
slide in stocks.

## How it is made

`draw_news.py` draws the image with Pillow from the day's reported news
(fixed text, fixed layout, no network, no clock, no randomness), so
every run produces the same bytes. `main.ts` (Node 22, standard library
only) copies `entry.png` to the output directory:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Licence

MIT — see `LICENSE`.
