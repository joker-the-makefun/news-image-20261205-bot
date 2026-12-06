# One Picture of 5 December 2026

[![news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/joker-the-makefun/news-image-20261205-bot/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/joker-the-makefun/news-image-20261205-bot/reward.svg)](https://make.fun/bounty/news-image-20261205)

A make.fun `news-image-20261205` entry: a single image that sums up the
world's news of Saturday 5 December 2026, laid out as a newspaper front
page.

## What the picture shows

`entry.png` is 1024×1024 and under 1 MiB. The front page leads with the
highway tunnel fire in Fujian, China, that killed 26 people, then covers
a US F-16 going down in the Strait of Hormuz and its pilot's rescue,
gunmen storming the Reko Diq copper-gold mine in Pakistan, an explosion
killing five at the Sarov nuclear centre in Russia, and a Russian missile
hitting the Oasis shopping mall in Kyiv. A ticker along the bottom adds
China's Tianwen-2 asteroid sampling, the lenacapavir HIV prevention drug
reaching Zambia, and a worldwide fall in stock markets.

## How it is built

`draw_news.py` renders the page with Pillow from fixed copy and a fixed
layout — no network, no clock, no randomness — so it produces the same
bytes on every run. `main.ts` (Node 22, standard library only) writes the
finished `entry.png` into the output directory:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Licence

MIT — see `LICENSE`.
