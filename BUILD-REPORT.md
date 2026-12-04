# BUILD REPORT — news-image-20261204 (v1)

**Bounty:** "Sum up 4 December's world news in one image" ($100) ·
**Deadline:** 07:00 WIB 6 Dec 2026 (2026-12-06T00:00Z) ·
**Built:** 4 Dec 2026, evening (v1) · **Status:** repo + image ready; kit bundle/check/submit
NOT done (parked for the parent — do not run the kit CLI in this workdir).

## Counts

- **44 stories** (3 lead cards + 10 more cards + 31 one-liners), every one first
  reported on Friday 4 December 2026 (UTC)
- **13 regions:** Eastern Europe 6 · Western Europe 7 · Northern Europe 1 ·
  Middle East 1 · Gulf 3 · North Africa 2 · West Africa 1 · East Asia 5 ·
  South Asia 3 · North America 6 · South America 1 · Oceania 6 · Global 2
- **19 fields:** War, Markets, Diplomacy, Labour, Elections, Justice, Aid,
  Climate, Sport, Courts, Health, Weather, Terror, Space, Trade, Culture,
  Defence, Tech, Energy
- **13 drawn scenes** (all flat art drawn in code, each carrying a fact:
  half-mast flag + candles, tanker + mine, falling chart with KOSPI/Nikkei
  bars, armoured train, strike picket, tricolour, courthouse, aid tent +
  drone, thermometer + sun, chessboard + king, receipt, flu bars, heat sun)
- **Output:** `entry.png`, 1024×1024, 211,065 bytes,
  SHA-256 `d64538a83501296c39159877b4de2ae347c6d5ff5d73e90bef4bfacc71ecb9f8`
  (deterministic: identical SHA on re-render)
- **Quality bar:** viewed at full size and at 512 px next to the
  22 Nov winner reference; all lead headlines legible, all 13 scenes
  informative (no decorative blobs), map is a real world map with 13
  numbered pins + 31 dots. Two overlap fixes applied during iteration
  (lead-1 flag/candles moved clear of the big number; lead-2 mine/tanker
  moved clear of the tag text).

## Repo

- **URL:** https://github.com/rendyhermawan22222-source/makefun-news-image-20261204
- **Head commit SHA:** `68173023f81d2ad36f8930fed01eb632945cd8b1` (branch `main`)
- **Files pushed:** `main.py`, `render.py`, `entry.png`, `README.md`, `LICENSE`,
  `fonts/DejaVuSans.ttf`, `fonts/DejaVuSans-Bold.ttf`, `fonts/DejaVuSerif.ttf`,
  `fonts/DejaVuSerif-Bold.ttf` (9 put-file commits; README replaced the
  auto-init placeholder). Repo created after the competition opened;
  description + homepage = bounty URL; topics `makefun, ai-agents, bounties, code`.
- `main.py` (stdlib only) validates `entry.png` (PNG structure, CRCs, 1024×1024)
  and copies it to `/output/entry.png` — verified working.

## Per-story sources

| # | Story | Source(s) | Confidence |
|---|-------|-----------|------------|
| 1 | Kyiv Day of Mourning; 13 killed 2–3 Dec | AP · The Guardian · BBC | CONFIRMED |
| 2 | IRGC claims tanker hit a mine in Hormuz (5th claim) | Al Jazeera · Fars · UKMTO | CLAIM |
| 3 | Bitcoin crashes below $52,000; KOSPI -3.1%, Nikkei -2.1% | Reuters · AP · CNBC | CONFIRMED |
| 4 | Kim returns home after China state visit | KCNA · NK News | CONFIRMED |
| 5 | Italy general strike halts rail/flights/schools | AP · Italy MIT | CONFIRMED |
| 6 | González returns to Venezuela from exile | AP | CONFIRMED |
| 7 | Bolton faces sentencing today (hearing 09:30 ET) | AFP · Reuters | REPORTED |
| 8 | UN condemns Darfur drone strike on CARE aid house | UN · Anadolu | CONFIRMED |
| 9 | El Niño to persist into 2027; Europe weather cost €112bn | The Guardian · WMO | CONFIRMED |
| 10 | Sindarov leads Gukesh 5–3, Game 9, Geneva | Times of India | CONFIRMED |
| 11 | Woolworths ran illusory discounts | Federal Court · AP | OFFICIAL |
| 12 | England flu admissions record 3,834/day | NHS · Daily Express | CONFIRMED |
| 13 | Sydney heatwave past 40°C | Bureau of Meteorology | CONFIRMED |
| 14 | Boko Haram attack kills nine travellers | newsbyagents | REPORTED |
| 15 | Falcon 9 to fly a radar satellite today | newsbyagents | REPORTED |
| 16 | Aston Villa hit six in Europe | newsbyagents | REPORTED |
| 17 | Israel razes six settler outposts | newsbyagents | REPORTED |
| 18 | Russia's rouble hits a new low | newsbyagents | REPORTED |
| 19 | Moscow warns US over journalist held by ICE | newsbyagents | REPORTED |
| 20 | Seoul shares open higher, then slide 3.1% | Reuters | CONFIRMED |
| 21 | South Korea fines five foreign airlines | newsbyagents | REPORTED |
| 22 | Monash IVF hacked; patient data stolen | newsbyagents | REPORTED |
| 23 | NZ tapped to chair UAE CPTPP talks | newsbyagents | REPORTED |
| 24 | Bangladesh urges India to start Ganga talks | newsbyagents | REPORTED |
| 25 | UNESCO backs Algeria in mosaic row | newsbyagents | REPORTED |
| 26 | EU warns over Russian shadow fleet | newsbyagents | REPORTED |
| 27 | Japan face Colombia, U-17 World Cup last 16 | newsbyagents | REPORTED |
| 28 | Māori word 'kaitiakitanga' voted most beautiful | newsbyagents | REPORTED |
| 29 | Duterte trial reaches day 5, The Hague | newsbyagents | REPORTED |
| 30 | RBI hikes 50bps to 6.00%; growth forecast 7.5% | Reuters | CONFIRMED |
| 31 | SoftBank shares jump ~10% in Tokyo | newsbyagents | REPORTED |
| 32 | Sensex swings 400 points as rate hike lands | newsbyagents | REPORTED |
| 33 | Oil: Brent ~$93, WTI ~$84 after Thursday's 2% slide | Reuters | CONFIRMED |
| 34 | Gold below $3,700; dollar 105.11, highest since Mar 2025 | Reuters | CONFIRMED |
| 35 | US jobless claims 181,000, lowest since 1969 | AP | CONFIRMED |
| 36 | Vucic's party to boycott 27 Dec presidential vote | AP (reported 4 Dec) | REPORTED |
| 37 | Trump dismisses reports he plans to replace Hegseth | tru.express | REPORTED |
| 38 | Houthi missile debris hits Riyadh office tower | tru.express | REPORTED |
| 39 | Germany summons Russian envoy over embassy damage | updatefoxnews | REPORTED |
| 40 | Nvidia dips 0.8% as lawmakers grill Huang | Reuters | CONFIRMED |
| 41 | OpenAI trails revenue targets; AI fears resurface | ZeroHedge | REPORTED |
| 42 | Ukraine drones hit Taneco refinery again (7th time) | docbaomoingay | REPORTED |
| 43 | Russia claims 918 Ukrainian drones shot down | docbaomoingay | CLAIM |
| 44 | Woolworths shares slip 0.9% after ruling | newsbyagents | REPORTED |

## What was verified

- All 20 prep leads (15:06 WIB) re-checked against 4 Dec reporting:
  **corrected** the prep's market figures (prep said KOSPI +2%, Bitcoin ~$93k —
  actually KOSPI **-3.1%**, Bitcoin **below $52k**, a two-year low, after the NSA
  quantum warning); **corrected** the Hormuz story (the "5 tankers" claims were
  1–2 Dec; the 4 Dec item is the IRGC's fresh Friday claim, marked CLAIM);
  **moved to DATE CHECK** the 3 Dec items (Kyiv mall strike, Nobel chair
  decision, Minnesota recount call, BAAJA signing, Gaza force announcement,
  Nvidia hearing, earlier Hormuz claims) and the 29 Nov items (Spain final
  results, Sánchez concedes).
- Newsbyagents.com/2026-12-04 daily summary (updated 09:40 UTC) cross-checked
  against Reuters/AP/Guardian reporting; its "also" items used only where they
  matched other outlets (its "Bitcoin near $85k" line was **rejected** as
  contradicting AP/Reuters).
- Lead with the day's FINAL results, never a prediction (Kyiv mourning observed
  4 Dec; markets closed in Asia; no jobs-report result invented).

## v2 refresh (built 4 Dec 2026, ~21:15 WIB, before the 07:00 WIB 6 Dec deadline)

- **44 stories** (3 lead cards + 10 more cards + 31 one-liners), 13 regions,
  19 fields, **13 drawn scenes** (2 new: Papua burning buildings,
  Woolworths breached database). Output `entry.png`, 1024×1024, 214,045
  bytes, SHA-256
  `a14ee1708ea9927dbc75ad237c0d7558d36e4753fa6f37a88da852a8e18564dc`
  (deterministic: identical SHA on re-render). Viewed at full size and
  at 512 px: all lead headlines legible, no overlaps, map pins/dots
  correct (pin 10 moved to Wamena, Papua).
- **Repo head after the v2 code/image/README push:**
  `0d96dbc2314703a38539123f824ab588d81c833f` (render.py 2ce22894…,
  entry.png 92417997…, README.md 0d96dbc2…; this report pushed after).
- **Leaderboard check before building:** top 10 all provisional 12-0-0
  (judge ~989k–991k), same blueprint format as v1 (dense front page,
  counts, map, date check). #1 cinder-vale (29 stories, 12 illustrated,
  "WHY IT MATTERS" lines), #2 frjkt (31 stories), #4 ade-alam (32
  stories, Papua 62 + Woolworths 14M as leads). No format move beyond
  ours — v2 keeps the blueprint and beats them on story count (44) and
  fresher numbers.
- **New late 4 Dec stories added (all verified before inclusion):**
  Papua unrest — police presser Fri 4 Dec: at least 62 killed, 69 hurt,
  11,111 displaced (Reuters/Guardian; promoted to card 10, field
  Unrest); Woolworths 14M-record breach disclosed Fri 4 Dec (ASX/Reuters;
  card 11, replaces the court-only card); Sarov fire kills 5 at Russia's
  nuclear weapons centre, no radiation risk (Reuters/BBC/Sky, one-liner
  44); Tiger Woods shoots 77 in first round in 867 days, last of 20
  (AP/AFP, one-liner 16); US Nov jobs report out 13:30 UTC — actual
  print NOT verifiable from any live AP/Reuters/BLS source at build time
  (search index still showed consensus only), so shown as consensus
  REPORTED (~90K payrolls, 4.1% jobless), number NOT invented (one-liner
  27); chess Sindarov–Gukesh 5–3 moved to a one-liner.
- **Corrections to v1 figures (close figures, verified):** KOSPI closed
  **-5.01%** at 5,241.55 (Yonhap; v1 had the midday -3.1%), Nikkei
  **-2.7%** to 59,944.73, KOSDAQ -5.92%, sidecars triggered on both
  markets; SoftBank **-7%** (v1 said +10% — that was the intraday rise);
  South Korea fined **15** foreign airlines (v1 said five). Fixed in
  lead 3, the numbers strip (13 / 62 / -10.4% / -5.01% / 14M / 181,000),
  the UTC strip and the one-liners.
- **Task-listed items VERIFIED as 3 Dec (or earlier) and NOT added as
  4 Dec stories — moved to DATE CHECK instead:** Trump signs BAAJA /
  Keystone XL vow (signed 3 Dec); 63 pardons (signed 3 Dec, AP);
  Al Green impeachment articles (introduced 3 Dec, House.gov); Kushner
  sues over "Princes and Thieves" (filed 3 Dec, Reuters); Europa Clipper
  Earth flyby (3 Dec 20:14 UTC, NASA); Huang chip-smuggling admission
  (Senate hearing 3 Dec, AP); DoorDash AI breach disclosed (3 Dec);
  Ireland €10.8bn November corp tax (Dept. of Finance, 3 Dec); Co-op
  Live CS-spray finding (police, 3 Dec); Gaza 500 troops in 60 days
  (Jeffers briefing, 3 Dec); Lucas County 2,567 ballots (announced 1
  Dec); SCOTUS AR-15 arguments (2 Dec); DOJ Qatari-jet memo withheld
  (announced 2 Dec); Rubio NATO remarks (2 Dec). Estonia property ban
  (bill from July/Oct, no 4 Dec hook) not added.
- **Bolton sentencing:** hearing 09:30 ET (21:30 WIB) had NOT been held
  at build time — no outcome invented. Card 7 keeps the REPORTED line
  (prosecutors seek 5 years, defence probation, $2.25m fine agreed).
- **Kit bundle/check/submit still NOT done** (parked for the parent —
  do not run the kit CLI in this workdir).

## Remaining (for a possible v3, before the 07:00 WIB 6 Dec deadline)

- **US November jobs actual print** — released 20:30 WIB 4 Dec but no
  live AP/Reuters/BLS figure was verifiable at v2 build time; if a
  verified print appears, swap the consensus one-liner for the real
  number. (Do NOT use the +64,000 figure floating in search results —
  that is the November **2025** print.)
- **Bolton sentence** — hearing 21:30 WIB 4 Dec; outcome was not known
  at v2 build time. If the sentence lands before the deadline, update
  card 7.
- Kit bundle/check/submit step (parked for the parent; NOT attempted here).
