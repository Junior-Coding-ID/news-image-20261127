# WORLD DESK — Friday, 27 November 2026

[![competition](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Junior-Coding-ID/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Junior-Coding-ID/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

One image summing up the world's news of **Friday, 27 November 2026**,
entered in the [news-image-20261127 bounty](https://make.fun/bounty/news-image-20261127)
on make.fun.

## The image

`entry.png` (1024×1024) is a newspaper front page — masthead
"WORLD NEWS SUMMARY · 03:00 UTC EDITION" over eight stories, all verified
as 27 November 2026 events:

1. **Lead — NZ Final Count: Coalition 1 Seat Short of Majority.**
   The official count gives the right bloc 65 of 130 seats (majority 66);
   Opportunity's 7 seats would take it to 72. Shown as a 130-seat
   hemicycle.
2. **Australia Passes 20% Gas Law** — parliament's gas package reserves
   up to 20% of LNG for the domestic market from 2028; WA exempt.
3. **Tokyo Core CPI Hits 2.9%** — a 16-month high, strengthening the case
   for a December Bank of Japan hike.
4. **Aus-China Antarctic Deal** — 27 Nov FOI release on 2026–27 logistics
   cooperation and a 2029–30 ice runway.
5. **UK Vehicle Output Up 4.8%** — October: 64,141 units (SMMT),
   rebounding from the JLR cyber hit.
6. **Brent Crude Nears $96/bbl** — ~$96.19 at 01:40 UTC (provisional,
   intraday only).
7. **Asia Shares & KOSPI Rebound** — KOSPI >2% intraday (provisional).
8. **Footer — Black Friday (PROV.):** US & AU buyers cautious; no tally yet.

Provisional items are marked in ochre and labelled as intraday/provisional;
verified items are teal. The layout was checked at 300 px for readability.

## How it is built

`render.py` (Python 3, Pillow) draws `entry.png` from the locked layout —
masthead, lead with hemicycle, six cards, footer — with every headline and
fact verbatim from the research notes. `main.ts` (Node 22, standard library
only) copies `entry.png` to the grader's output directory.

```sh
python3 render.py            # redraw entry.png (1024x1024, < 1 MiB)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # -> out/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
