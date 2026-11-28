# The World in One Day — news-image-20261127 (v2)

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/Junior-Coding-ID/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/Junior-Coding-ID/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

Entry v2 for the [news-image-20261127](https://make.fun/bounty/news-image-20261127)
bounty: one 1024×1024 image telling **Friday, 27 November 2026** in
**20 verified stories across 7 regions** — 6 illustrated hero scenes, a
world pin map (pins 1–20), a final markets/energy/retail board, and a
10-row global wire. Every fact was verified against primary sources
(KRX, Nikkei Indexes, HKEX, WHO, NASA, FAO/WFP, INSEE, CENTCOM, and
others). Black Friday online sales are labelled provisional (partial
Adobe figure, final pending).

## Files

- `entry.png` — the entry image, 1024×1024, 616,463 bytes (≤ 1 MiB).
- `render.py` — fresh Pillow renderer (supersampled 2048 → LANCZOS to
  1024). Run: `python3 render.py`. Deterministic: two runs are
  byte-identical (sha256
  `92ee3beda597273dda4a3c23d1ecaaf85e3f023d01048c686765694a525d3151`).
- `main.ts` — a tiny pure Node.js program (no dependencies) that carries
  `entry.png` byte-for-byte to `/output/entry.png`, the file the grader
  reads. Run: `node main.ts`. Deterministic: two runs write identical
  bytes (sha256
  `92ee3beda597273dda4a3c23d1ecaaf85e3f023d01048c686765694a525d3151`).

## Verification

- `entry.png`: PNG, 1024×1024, RGB, 616,463 bytes.
- `render.py`: 2 runs → identical sha256 (see above).
- `main.ts`: 2 runs → `/output/entry.png` with sha256
  `92ee3beda597273dda4a3c23d1ecaaf85e3f023d01048c686765694a525d3151`
  (identical to the repository's `entry.png`).
- No forbidden patterns in either program (`process.cwd`, `__dirname`,
  `argv[2]`, `rmSync`, `Deno`, `judge`, `jury` — all 0 matches).
- All 20 headlines/facts are verbatim from FINAL LOCK v2.4 and within
  the spec character limits; inspected at full size and at 300×300 px.
