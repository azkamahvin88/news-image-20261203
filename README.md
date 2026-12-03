# Thursday 3 December 2026 — The World on One Page

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/azkamahvin88/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/azkamahvin88/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

An entry for [make.fun's news-image-20261203](https://make.fun/bounty/news-image-20261203)
— "Sum up 3 December's world news in one image".

![Thursday 3 December 2026 — The World on One Page](entry.png)

## What it is

A one-page newspaper front page, 1024×1024, drawn entirely in code:
40 stories from Thursday 3 December 2026 (7 regions, 17 fields), 3 large
hero scenes (US Senate sends the Epstein files bill to Trump; Russian
strikes kill 24 in Ukraine and damage the German embassy in Kyiv;
Gukesh draws Game 7 against Sindarov in Geneva), 10 more pictured
stories, a world map with numbered pins, an IST timeline strip, a
numbers strip, a DATE CHECK box and a HOW SURE legend
(OFFICIAL / CONFIRMED / REPORTED / CLAIM). Every story carries its
source; stories from 1–2 December are named only in the DATE CHECK box
as left out. See [STUDY.md](STUDY.md) for the winner study, the
candidates considered, and the verification notes.

## How it runs

`main.ts` (Node 22, standard library only) copies the committed
`entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`) and
verifies the copy landed whole. It is deterministic: two runs write
byte-identical output.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`draw.py` is the program that drew `entry.png` (PIL + DejaVu fonts, no
network, no clock). Re-running it regenerates the same image.

## License

MIT — see [LICENSE](LICENSE).
