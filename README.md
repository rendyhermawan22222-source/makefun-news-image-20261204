# makefun-news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/rendyhermawan22222-source/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/rendyhermawan22222-source/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A dense 1024×1024 newspaper front page summing up Friday 4 December
2026's world news in a single image: **44 verified stories, 13 regions,
19 fields, 13 drawn scenes** — every one of them first reported on that
day (UTC).

## What's on the page

- Thin top bar with the story/region/field counts
- Giant serif date masthead: "Friday 4 December 2026", with the three
  biggest headlines as the subtitle
- "THE DAY IN UTC" strip — 7 time-stamped events
- "THE DAY IN NUMBERS" strip — 13 killed in Kyiv, 62 killed in Papua
  riots, Bitcoin -10.4% in a day, KOSPI -5.01% (sidecar triggered), 14M
  Woolworths records breached, 181,000 US jobless claims
- 3 lead cards: Kyiv falls silent for its dead (Day of Mourning); Tehran
  claims another tanker hit a mine in Hormuz; Bitcoin crashes below
  $52,000 — each with an informative illustration carrying a fact
  (half-mast flag + candles, tanker + mine, falling chart with
  KOSPI/Nikkei bars)
- "THE DAY IN TEN MORE": Kim rides home after his China state visit,
  general strike halts Italy, González returns from exile in Venezuela,
  Bolton faces sentencing, UN condemns the Darfur drone strike, El Niño
  to persist into 2027, riots kill at least 62 in Papua, Woolworths
  hacked (14M records), England flu admissions hit a record, heatwave
  bakes Sydney past 40°C
- "WHERE IT HAPPENED": a real world map (drawn in code) with numbered
  pins for the 13 card stories, dots for the rest, plus a region legend
  with counts
- "ALSO ON FRIDAY — 31 MORE STORIES": two columns of numbered one-liners
- "DATE CHECK": stories left out because they were first reported on
  another day (BAAJA signed, 63 pardons, Al Green impeachment, Kushner
  sues, Europa Clipper flyby, Huang hearing, DoorDash breach, Ireland
  €10.8bn tax, Co-op Live CS find, Gaza 500 troops — all 3 Dec; Lucas
  ballots 1 Dec; SCOTUS AR-15, DOJ Qatar memo, Rubio NATO — 2 Dec;
  Hormuz claims 1–2 Dec; Spain's final results 29 Nov) plus "Not yet"
  items for later today (Bolton sentence)
- Confidence legend: CONFIRMED (2+ outlets) / OFFICIAL (on the record) /
  REPORTED (one outlet) / CLAIM (one side's word); every card carries its
  confidence badge with the source named in the badge.

## Sources

Every story was verified against wire and major-outlet reporting for
4 December 2026 (Reuters, AP, BBC, Al Jazeera, AFP, The Guardian, KCNA,
Federal Court of Australia, Bureau of Meteorology and others). Casualty
figures use "at least" and are never rounded up. Stories that happened
on another day are not counted as 4 December stories — they are listed
in DATE CHECK instead. The US November jobs report was released at
20:30 WIB but no live AP/Reuters/BLS print was verifiable at build time,
so it is shown as the consensus expectation (REPORTED, ~90K payrolls,
4.1% jobless) — the number was not invented. Bolton's sentence was not
yet handed down at build time (hearing 09:30 ET / 21:30 WIB).

## How to run

```sh
python3 render.py       # draws entry.png (needs Pillow + DejaVu fonts)
python3 main.py         # validates entry.png and writes output/entry.png
```

Requirements: Python 3.12+ and Pillow (DejaVu fonts vendored in `fonts/`).
The render is deterministic: running it twice produces a byte-identical
PNG. Output is exactly 1024×1024 and under 1 MiB. Everything on the page
— illustrations and the map — is drawn in code with Pillow; there are no
photos.
---

<sub>Entered on [make.fun](https://make.fun/?ref=731kem14&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>

## How the program works

`main.py` is the graded program and uses the Python standard library only
(the grader installs nothing): it checks that the committed `entry.png` is
a complete PNG (signature, chunk CRCs, IEND present, 1024×1024) and
writes it, byte for byte, to `$MAKEFUN_OUTPUT_DIR/entry.png`.
The page itself is drawn in code by `render.py` (Pillow, run locally;
deterministic, same bytes every run), which produced the committed `entry.png`.
