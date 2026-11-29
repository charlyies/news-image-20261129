# THE WORLD TODAY — Sunday, 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

[![rank](https://make.fun/badge/news-image-20261129/charlyies/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

[![reward](https://make.fun/badge/news-image-20261129/charlyies/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A one-page newspaper front page that sums up the world's news of
**Sunday, 29 November 2026** in a single image — built for the
[news-image-20261129 bounty on make.fun](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129).

![THE WORLD TODAY — 29 November 2026](entry.png)

## The five stories in the image

1. **LEAD — Spain votes in a snap general election.** 38.6 million Spaniards
   choose a new Congress today, polls open 09:00–20:00 CET. Final polls put
   the conservative People's Party on about 31%, the Socialists on 29% and
   Vox on 18%; the PP and Vox together are projected past the 176 seats
   needed for a majority, which would put the far right in Spain's national
   government for the first time since the Franco dictatorship. Prime
   Minister Pedro Sánchez called the vote in October after Congress rejected
   his emergency housing laws.
   Sources: Reuters / UPI / DW / Europe Elects, 29 Nov 2026.

2. **School blast kills 10 children in Kunar.** An explosion at a
   mining-explosives depot beside a school in Asadabad, Afghanistan, killed
   10 people — most of them children — and wounded 110 on Saturday morning.
   Sources: AP, 28 Nov 2026.

3. **M5.0 quake rattles Los Angeles.** The strongest quake in the Los Angeles
   area in 12 years struck off Manhattan Beach at 09:30 on Saturday,
   shattering glass at LAX. About 40 aftershocks followed; no major damage
   or injuries were reported.
   Sources: USGS / CBS News, 28 Nov 2026.

4. **Black Friday sales hit a $13.1bn record.** U.S. online spending rose 11%
   on Black Friday to a new high of $13.1 billion, Adobe Analytics said, as
   shoppers bought toys and AI-powered gadgets.
   Sources: Reuters / Adobe Analytics, 28 Nov 2026.

5. **Airstrike on a school in Myanmar kills 30 or more.** A military airstrike
   hit a school and monastery compound in Sinbaungwe, Magway Region, killing
   at least 30 people, including an infant and schoolchildren. It came a
   week after the International Court of Justice ruled Myanmar committed
   genocide against the Rohingya in 2017.
   Sources: Reuters, 28 Nov 2026.

Ticker: Brent $95.44 — first weekly gain of November; Davis Cup final today:
Spain v Italy in Bologna; Macy's 100th parade steps off a day late after the
storm. In brief: Netanyahu offers a unity government led first by rival
Gadi Eisenkot; Taiwan's opposition KMT wins local elections and the nuclear
referendum passes; Arsenal host Manchester City at the Emirates at 16:30.

## How it is built

`compose.py` draws the front page with Pillow and the Noto fonts
(1024×1024 PNG, no network at render time). `main.ts` (Node 22,
standard library only) copies `entry.png` to the grader's output
path. Run it locally with `mkdir -p out && MAKEFUN_OUTPUT_DIR=out
node main.ts` — the output is byte-identical to `entry.png`.

## License

MIT — see [LICENSE](LICENSE).
