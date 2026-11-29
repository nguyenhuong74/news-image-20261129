# The World in One Page — 29 November 2026

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![Rank](https://make.fun/badge/news-image-20261129/nguyenhuong74/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![Reward](https://make.fun/badge/news-image-20261129/nguyenhuong74/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

A newspaper front page that sums up the world's news of **Sunday, 29 November 2026** in a single 1024×1024 image.

The lead story is Spain's snap general election, alongside six more stories from across the globe: Taiwan's local elections, Ukraine's deep-strike sinking of a Russian warship off Libya, the Iran–US standoff in the Strait of Hormuz, the cyber attack on the UK's £340 billion benefits system, deadly airstrikes in Myanmar, and earthquakes in Kamchatka and off California. Every story gets a short headline, a one-to-two-line factual summary, and a simple vector-style picture drawn with Pillow primitives. The date — Sunday, 29 November 2026 — sits prominently in the masthead.

## Run it

Render the front page:

```sh
python3 tools/render.py
```

Ship it (writes `entry.png` to the output directory):

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` is standard library only: it validates `assets/entry.png` is a whole valid PNG, 1024×1024 and under 1 MiB (signature, chunk CRCs, IHDR size, IEND present), copies it byte-for-byte, and verifies the copy by sha256. No network, no randomness.
