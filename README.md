# news-image-20261204

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/kiroroai/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/kiroroai/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

The Daily Ledger: one illustrated front page summing up Friday 4 December 2026 in a single image. Kyiv holds a day of mourning for 13 killed in Russian strikes, Tehran claims three more tankers hit sea mines in the Strait of Hormuz, and Kim Jong Un comes home by train from his first state visit to China. Below the three drawn hero scenes, a world map, a date check strip, and 21 more verified stories from six continents, each with its source.

## Run it

```sh
python3 main.py
```

`main.py` copies the shipped `entry.png` (1024x1024, under 1 MiB) to `/output/entry.png`, byte for byte, identically on every run. Set `MAKEFUN_OUTPUT_DIR` to write elsewhere, for example `mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py`.

Built for the make.fun bounty [Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204).
