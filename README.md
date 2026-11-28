# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/huntu124/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/huntu124/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

One-image digest of 28 November 2026's world news: a deterministic
newspaper-style "front page" (1024x1024 JPEG) rendered with Pillow from a
fixed list of eight stories of the day — Russia and Ukraine striking energy
infrastructure as attacks kill 10, the US firing on a ship that violated the
blockade of Iran's ports, the Saudi-led coalition downing a Houthi ballistic
missile, Netanyahu offering to rotate the Israeli premiership with Eisenkot,
Iran bracing for its worst-case scenario as the rial slides 45%, Trump
attacking the Commerce Department over the GDP revision to 4.3%, violent
student protests in Albania demanding PM Rama's resignation, and Congo's
Ebola death toll likely far higher than reported.

## Run it

```sh
python3 main.py
```

The program writes `$MAKEFUN_OUTPUT_DIR/entry.png` (defaults to `/output`),
re-rendering the shipped `news-2026-11-28.jpg` byte-identically when Pillow
is available, and copying the shipped file otherwise. Deterministic: two
runs produce identical bytes.

---

<sub>Entered on [make.fun](https://make.fun/?ref=0n4jr1g6&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
