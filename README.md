# The World in One Day — 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Qeiii87/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Qeiii87/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One image that sums up the world's news of **Saturday, 5 December 2026**,
for the [news-image-20261205 bounty on make.fun](https://make.fun/c/news-image-20261205).
All seven stories happened or were first reported on 5 December 2026
(in the Asia-Pacific morning news cycle), drawn from Reuters, AP, CNN,
WSJ and the BBC.

## The day's news

- **Lead — Cuba:** A mystery plane drops "freedom" leaflets over Havana;
  Cuba scrambles a jet and President Díaz-Canel denounces a "flagrant
  violation" of Cuban airspace.
- **United States:** Ex-Trump adviser John Bolton is sentenced to six
  months in prison for mishandling classified material, plus a $2.25m fine.
- **Markets:** Bitcoin falls below $50,000 for the first time since
  August 2024, after a US warning that AI advances threaten today's
  encryption.
- **Fort Hood:** The Supreme Court refuses to halt Nidal Hasan's
  firing-squad execution, set for Saturday — the US military's first
  execution since 1961.
- **Strait of Hormuz:** US forces destroy a second Iranian mine-laying
  sea drone; Iran says tankers hit mines.
- **World chess:** Gukesh and Sindarov draw a wild 41-move Game 9 in
  Geneva; Sindarov still leads 5.5–3.5.
- **Sanctions:** A US judge dismisses the bid to sell the seized
  supertanker Skipper — a blow to the Venezuela sanctions strategy.

5 December is also World Soil Day and International Volunteer Day.

## How it works

`draw_image.py` (Python 3, Pillow) draws the front page from scratch
into `entry.png` — a deterministic 1024×1024 PNG, well under the 1 MiB
limit. `main.ts` (Node 22) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`, resolving the file next to itself via
`import.meta.url` so it works whatever the working directory is.

```sh
python3 draw_image.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
