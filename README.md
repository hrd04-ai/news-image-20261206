[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/hrd04-ai/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/hrd04-ai/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

# World News — Sunday, 6 December 2026

Entry for the make.fun bounty
[news-image-20261206](https://make.fun/bounty/news-image-20261206):
one 1024×1024 PNG newspaper front page summarising world news of
Sunday, 6 December 2026. The date is printed large in the masthead
and again in the footer; stories span the Middle East, Asia,
Americas, Africa, Europe-facing culture and US technology.

## Stories shown (with sources)

1. **Lead — US F-16 down near Strait of Hormuz; pilot rescued by
   drone boat.** Washington probes possible friendly fire; pilot in
   good shape. Sources: CNN (4 Dec 2026), WSJ, AP, CENTCOM post.
2. **Asia, security — Militants storm Pakistan mine; 8 killed.**
   Reko Diq copper-gold camp attacked; 3 foreigners among the dead,
   hostages seized. Sources: BBC via news summaries, WH News.
3. **Asia, disaster — China tunnel fire kills 26.** Truck blaze in
   Fujian expressway tunnel late Friday. Source: state media via
   WH News.
4. **Americas, justice — US executes Fort Hood shooter.** Nidal
   Hasan put to death by firing squad for the 2009 attack that
   killed 13. Source: BBC News (5 Dec 2026).
5. **Americas, politics — Trump picks Waltz as press secretary.**
   UN ambassador Mike Waltz becomes White House spokesman from
   1 Jan 2027. Sources: Daily Jagran headlines for 6 Dec 2026, BBC.
6. **Africa, migration — 23 migrants die off Tunisia.** Boat sinks
   in Mediterranean crossing. Sources: SAMAA TV / Ghanamma reports.
7. **Culture — Henna wins UNESCO heritage listing.** India joins 16
   nations in the shared henna inscription decided in Xiamen.
   Source: Press Information Bureau, India (4 Dec 2026).
8. **Technology — Nvidia delays filing, discloses control
   weaknesses.** CEO Jensen Huang faces Congress over chip
   smuggling claims. Sources: Argus weekly recap, Fox News.

In Brief: Indonesia showcases a $194B investment pipeline at the
New Asia Forum in Bali; India and Angola sign seven MoUs; world
chess champion Gukesh draws Sindarov in game eight; Australia
swelters in a heatwave. Sources: Daily Jagran 6 Dec 2026
headlines, The Guardian.

## How it is made

`make_image.py` draws the whole front page from scratch with
Pillow — masthead with the date, a lead-story panel, a 2×3 story
grid with simple shape pictograms, a technology strip and an
"In Brief" block. Fixed layout and colours, no randomness, no
timestamps: the output is deterministic. `main.py` copies the
rendered `entry.png` into `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output/entry.png`) and verifies the copy by sha256.

Run: `python3 make_image.py && python3 main.py`
