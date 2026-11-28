# The Friday Ledger — The World in One Day, 27 November 2026

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Orochim25/news-image-20261127-acct2/rank.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Orochim25/news-image-20261127-acct2/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One broadsheet image summing up the world's news of **Friday 27 November 2026**:
40 stories across 10 regions, drawn as a flat-vector newspaper page.

## What's on the page

- **Top story:** a tanker hit in the Strait of Hormuz pushes Brent to $97.71 a barrel, with $100 in reach.
- **Also leading:** the EU summit fails on the €45 billion Ukraine loan, and Russia fires 155 drones at Ukraine overnight.
- **Six more heroes:** Gaza, the Ebola toll in Congo (12,021 cases), New Zealand's coalition losing its majority 65–65, the Thanksgiving storm, the Houthi strike on Aramco at Jazan, and rising Russian sabotage in Europe.
- **The Day in UTC** timeline, **The Day in Numbers** (40 / 10 / $97.71 / 155 / 12,021 / 65–65), a world map with numbered story dots and a region index, the full numbered ALSO list, a DATE CHECK bar, and a footer guaranteeing every story happened or was first reported on 27 November 2026.

## How it is built

`build.py` draws `entry.png` (1024×1024) from scratch with PIL — no photos, no network, no randomness, so running it twice writes identical bytes. `main.py` copies that image to `/output/entry.png`.

## License

MIT — see `LICENSE`.
