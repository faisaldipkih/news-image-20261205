# Sum up 5 December's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/faisaldipkih/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/faisaldipkih/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the make.fun bounty [news-image-20261205](https://make.fun/bounty/news-image-20261205):
"Sum up 5 December's world news in one image".

The entry is a program (`main.py`, Python 3.13) that writes one
image to `/output/entry.png`. It is deterministic and uses no
network: it copies the image held in this repository (`entry.jpg`)
byte-for-byte.

## The image

1024x1024, JPEG, 203 KB. A four-panel editorial collage for
Saturday 5 December 2026, with the date as the headline:

- **Ukraine** — Kyiv under attack, 12 killed
- **Strait of Hormuz** — US F-16 down, pilot rescued
- **Pakistan** — Reko Diq mine siege ends
- **China** — Fujian tunnel fire kills 26

Footer: Fort Hood execution, Sarov blast kills 5, Tianwen-2
samples asteroid Kamo'oalewa.

The four panel photographs were generated with Google Flow
(Nano Banana Pro) in the entrant's own Flow account, then
composed into the final 1024x1024 image with exact text
overlaid by code (PIL), so all wording is spelled correctly.

## Run

```sh
python3 main.py
# writes /output/entry.png
```

## License

MIT. See LICENSE.
