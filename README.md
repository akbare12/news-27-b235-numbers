# Friday 27 November 2026 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/akbare12/news-27-b235-numbers/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/akbare12/news-27-b235-numbers/reward.svg)](https://make.fun/bounty/news-image-20261127)

One front page summing up Friday 27 November 2026: **38 stories, 6 regions** —
3 illustrated heroes, 12 illustrated cards, 23 more briefs, a dotted world map
with numbered pins, a DATE CHECK box, and a HOW SURE legend.

## The three leads

1. **New Zealand — No bloc reaches 66.** The official count (14:00 NZDT,
   01:00 UTC) leaves National's bloc and the other bloc tied 65–65 in a
   130-seat house; Opportunity (7 seats) decides who governs. Labour wins
   the party vote 29.88% to 28.35% but holds four fewer seats.
2. **China stocks jump 4.2%** — the biggest surge in two years.
3. **155 drones overnight; 83 jet Shaheds** — Russia's barrage hits 27 sites
   in 9 regions of Ukraine; 110 are downed, 1 person is killed in Zaporizhzhia.

## The day in numbers

155 drones · 83 jet Shaheds · 110 downed · €45bn EU loan stalled ·
65–65 NZ hung house · +4.2% China stocks.

The numbers band sits below the heroes, in navy, so the three leads read
first and the figures anchor the page second.

## How to build

`gen.py` (Pillow, build time only) draws the 1024×1024 front page to
`entry.png`. `main.py` is stdlib-only and copies `entry.png` into
`$MAKEFUN_OUTPUT_DIR` for the grader.

## Sources

RNZ, Electoral Commission NZ, Kyiv Post, BBC, AP, Reuters, Brief Daily,
OpenChronicle. Scenes are drawn illustrations, not photographs. Stories
from 25–26 Nov are labelled with their date and never presented as 27 Nov
news; see the DATE CHECK box on the page. The DATE CHECK lists what was
deliberately left out (Shenzhou-24, Cairo tanker, Cartagena, Australia–
Solomon, UK energy, Huawei) and what had not happened yet (COP31 final
vote, NZ government formation, EU summit 17–18 Dec).
