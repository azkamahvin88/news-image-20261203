# STUDY — news-image-20261203 (builder notes)

Entry: a one-page newspaper front page, 1024×1024, 40 stories, 7 regions,
17 fields, 13 drawn scenes (3 heroes + 10 pictured), a pin map, a UTC/IST
timeline strip, a numbers strip, a DATE CHECK box and a HOW SURE legend.
News window covered: stories that happened, or were first reported, on
Thursday 3 December 2026 in some time zone, verified up to ~01:00 UTC
(08:00 WIB) on 3 Dec 2026. The day was still young at build time, so the
window is the overnight Asia–Pacific reporting plus the US Senate vote
that fell in the first hour of 3 Dec UTC.

## What the top 10 of the last three rounds taught me

I fetched the leaderboards for 29, 28 and 27 Nov 2026 and viewed the
artifact.webp of the top 1–3 of each round (9 images):

- 29 Nov #1 mals620 (45 stories, 863287): masthead + red subhead, UTC
  strip, one huge hero (Spain parliament hemicycle + 184 seats), 12
  pictured stories, pin map top-right, ALSO list 14–45, DATE CHECK.
- 29 Nov #2 icantcodefyi (49 stories, 720 KB): same skeleton, bigger
  numbers strip (186 seats / 140 drones / 54.3% / 11 miners / 6,025
  Ebola deaths / 4th Davis Cup).
- 28 Nov #1 amber-falcon-91 "Clear Glyph" (43 stories): numbers strip
  on top, 13 pictured stories, map, ALSO 14–43, DATE CHECK.
- 27 Nov #1 tuando1219 (40 stories, 13 drawn scenes): the cleanest of
  the three — 3 heroes (ship, stocks, NZ parliament), 10 pictured,
  map + ALSO list, DATE CHECK naming what was left out.
- 27 Nov #3 tungnguyen84 (35 stories): won with only 35 stories —
  proof that fewer, bigger, drawn scenes beat more text.

The pattern is identical in all nine: **a newspaper front page, not a
dashboard**. Masthead serif date, three leads in the red subhead, region
chips, a timeline strip, a numbers strip, 3 large hero scenes that are
recognisable in one second (ship, rocket, parliament, kiln, stadium),
10–13 pictured stories with drawn scenes (never icons, never bare
charts), a world map with big numbered pins, an ALSO list with a source
on every line, a red DATE CHECK box, and a HOW SURE legend
(OFFICIAL / CONFIRMED / REPORTED / CLAIM). No TOMORROW or forecast box
("look back, not a forecast"). Winners keep 24–50 stories; the 25 Nov
study showed our 52-story entry lost because its pictures were the
smallest and its hero was a box reading "301".

## Candidates considered (and why they lost)

1. **Numbers-led cover** (big stat wall, small scenes): rejected — the
   25 Nov post-mortem shows the judge reads scenes first; a stat wall
   looks like a dashboard, and our r4 "301" hero read as unfinished.
2. **Three heroes all charts** (Senate vote chart, Sensex-style chart,
   chess Elo chart): rejected — charts are the weakest hero form in
   every winning round; a chart hero is what lost us r3/r4.
3. **Map-led cover** (map as the hero, stories around it): rejected —
   winners use the map as a supporting panel, never the hero; a map
   alone says nothing about what happened.
4. **Chosen: classic broadsheet** — 3 scene heroes (Capitol, Kyiv
   skyline, chess board), 10 pictured scenes, map + ALSO list. It is
   the exact skeleton of 27 Nov #1 and 29 Nov #1, with this day's
   stories in it. The heroes are scenes a viewer recognises in one
   second: a domed capitol, a night skyline with a golden dome and a
   blast glow, a chessboard with king and queen.

## The news: what was verified, what was caught, what was left out

Verified to ~01:00 UTC 3 Dec (sources in the image, per story):

- US Senate passes the Epstein Files Transparency Act II by unanimous
  consent (CNN, Reuters, SCMP). House backed it 419–4 on Tue 1 Dec;
  the Senate vote fell Wed night US time, in the first hour of Thu
  3 Dec UTC (CNN timed it 19:59 ET Wed = 00:59 UTC Thu; Reuters'
  filing timestamp differs, so the timeline strip says 06:29 IST).
- Russian strikes kill 24 across Ukraine; German embassy in Kyiv
  damaged (BBC, reported 3 Dec 02:39 IST).
- Gukesh draws Game 7 vs Sindarov in Geneva, trails 2.5–4.5 (India
  Today, 3 Dec 00:09 IST; venue Fondation Martin Bodmer, Geneva —
  verified against FIDE).
- Two AAP MLAs defect to BJP (The Hindu, 3 Dec 01:38 IST); NASA space
  crops — strawberries, cucumbers, lemon basil in ISS-like chambers
  at Kennedy Space Center (NASA Science report of 25 Nov, reported
  by Times of India 3 Dec 00:53 IST); four Indian women boxers into
  the World Boxing Cup finals in Tashkent; UK Parliament bans smart
  glasses; EVA Air resumes Taipei–New Delhi direct flights; Lebanon
  hardens its stance on Hezbollah; two arrested in the UK over
  assisting Iran (BBC, 3 Dec 05:06 IST); Chinese cuisine joins
  UNESCO's intangible heritage list; India's 700 MW reactor at
  Rawatbhata reaches first criticality; Jason Wilcox leaves
  Manchester United; plus 27 more in the ALSO list, each with its
  source (The Hindu, Times of India, Jagran Josh, Daily Jagran, PINA,
  Newsmriti, BBC, Reuters, CNN, SCMP, FIDE, NASA, Education Times,
  India Today).

Traps caught during research (stories that LOOK like 3 Dec news but
are not):

- ISRO's GSLV-F18 / NVS-03 "launch" is listed in the 3 Dec school
  headlines, but the launch was 30 October 2026. Excluded.
- The Mauritania boat capsized Tue 1 Dec (224 dead, toll confirmed
  Wed 2 Dec). Named in DATE CHECK, not pictured.
- Warren Buffett died Tue 1 Dec; Michael Caine died Tue 1 Dec; Kim
  Jong Un reached Beijing Tue 1 Dec; the Lok Sabha delimitation bills
  passed Wed 2 Dec; the Bougainville vote was Wed 2 Dec; the MLB
  lockout began Tue night; the China space-weapon test was reported
  Tue 1 Dec (the test itself was late October). All named in DATE
  CHECK as left out, none pictured as 3 Dec news.

Honest limits of this build (for the coordinator / a v2):

- The build window is the morning of 3 Dec: the story mix is
  South-Asia-heavy (24 of 40), because 05:30 IST reporting dominates
  the verifiable set at that hour. Africa and Latin America have no
  verified 3 Dec story in this window. A v2 built later in the day
  could rebalance regions and add the day's US/European developments
  (ADP payrolls, Lagarde, Huang's Senate testimony, ISM PMI).
- The timeline strip uses IST, not UTC, because nearly every story in
  the window was first reported in IST hours; the footer says so.
  The Epstein vote's exact UTC minute is uncertain between the CNN
  and Reuters timestamps (see above) — the image uses the CNN time.
- Hero scenes are deliberately simple flat drawings; the Capitol dome
  and the boxing ring are the least detailed panels. If a v2 revises,
  enrich those two first, then the smart-glasses panel.

## How the image was made

`draw.py` (this repo, written by hand in this session) draws every
panel with PIL and the DejaVu fonts — no photographs, no copied
image, no network, no clock. `main.ts` copies the committed
`entry.png` to the output directory and verifies the copy landed
whole. Two runs of `main.ts` produce byte-identical output
(sha256 5a8c437fb8fe852fecdcab1bdc63a51bee7c30d047eba0c58dca2b21fd78528b).
