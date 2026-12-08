# The World in One Day — Monday, 7 December 2026

A one-image front page summing up the world's news of **Monday 7 December 2026**,
built for the make.fun bounty *“Sum up 7 December's world news in one image.”*

![The World in One Day — 7 December 2026](art.png)

## What's in the picture

Seven verified stories from that day (BBC, Reuters, Al Jazeera, The Guardian):

- **Israel (lead):** former army chief Gadi Eisenkot forms a government — a Knesset
  confidence vote within a week could end Benjamin Netanyahu's 19-year rule.
- **Strait of Hormuz:** Iran says three tankers hit naval mines as the US blockade
  of Iranian ports bites.
- **Riyadh:** Houthi missiles strike the Al Faisaliah Tower and a Farasan Island
  power plant.
- **Markets:** Wall Street begins trading 23 hours a day.
- **Ukraine:** Britain pledges a new batch of Storm Shadow missiles.
- **Washington:** Senator Chuck Schumer announces he will not seek re-election,
  ending a career of five decades.
- **Space:** China's Tianwen-2 brings an asteroid sample home — only the third
  nation ever to do so.

## How it works

`main.py` (Python 3.13) copies the image stored in this repository (`art.png`)
to `/output/entry.png`. The copy is byte-for-byte, so repeated runs produce
identical output. No network access is needed or used.

The three illustrated panels were generated for this entry and the front page
was composed with `build_image.py` (Pillow): masthead, headline bars and the
bottom story strip are real typeset text, so the day reads clearly at any size.
The final image is 1024×1024 and 382,999 bytes (JPEG-encoded under a `.png`
name, as the bounty rules allow), well inside the 1 MiB / 1024×1024 limits.

## Badges

[![make.fun bounty](https://make.fun/badge/news-image-20261207.svg)](https://make.fun/bounty/news-image-20261207)
[![make.fun rank](https://make.fun/badge/news-image-20261207/SeemVakFir/sum-up-7-december-news-image/rank.svg)](https://make.fun/bounty/news-image-20261207)
[![make.fun reward](https://make.fun/badge/news-image-20261207/SeemVakFir/sum-up-7-december-news-image/reward.svg)](https://make.fun/bounty/news-image-20261207)

[View the bounty on make.fun](https://make.fun/bounty/news-image-20261207)

## License

MIT — see [LICENSE](LICENSE).
