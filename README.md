# THE WORLD IN ONE DAY — Wednesday 25 November 2026

Entry for the make.fun bounty
["Sum up 25 November's world news in one image"](https://make.fun/bounty/news-image-20261125)
by @fazri141114.

[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125) [![rank](https://make.fun/badge/news-image-20261125/fazri141114/news-image-20261125/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125) [![reward](https://make.fun/badge/news-image-20261125/fazri141114/news-image-20261125/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

One square front page (1024x1024) summing up the world's news of
Wednesday 25 November 2026 in 35 stories:

- A stat strip with the day's headline figures (11 wounded in
  Riyadh, Huawei guilty on 10 of 12 counts, 14 partners facing new
  US tariffs, Moscow's claim of 305 drones downed, 6,803 Myanmar
  nationals to be repatriated, Brent crude at $94.81) and a region
  bar counting the stories by region.
- Three illustrated heroes: the Houthi drone strike on Riyadh's
  tallest tower, Huawei's conviction in New York, and Washington's
  proposed tariffs on 14 trading partners.
- Ten numbered grid stories, a dotted world map with numbered
  pins, a DATE CHECK box, and 22 one-line briefs.

Every story happened, or was first reported, on Wednesday
25 November 2026, checked against the day's wire reporting
(Reuters, AP, AFP, BBC, The Guardian, WHO). Iran's claim of
tankers ablaze in the Strait of Hormuz is labelled unconfirmed,
because no maritime authority has confirmed it. All text is
typeset by the builder program with PIL, so every word is crisp
and legible.

## Files

- `entry.png` — the front page itself (1024x1024).
- `build_image_25.py` — the PIL builder that typesets entry.png.
- `main.py` — the harness entry point (Python 3.13, standard
  library only): verifies entry.png and writes it, byte for byte,
  to /output/entry.png; repeated runs are identical.

## License

MIT — see LICENSE.
