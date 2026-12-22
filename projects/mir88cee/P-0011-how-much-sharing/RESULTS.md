# Results: How many nonsignificant studies have to be shared to undo publication bias?

Question: [P-0011](../../../priorities/P-0011.md), "How should existing studies be incorporated into the design of future studies?"
Pre-registration: projects/mmx76/P-0011-how-much-sharing

Written by: AI (Claude). No person has checked these results yet.

## In short

**The data can't settle how much sharing is enough.** When half of the nonsignificant studies were shared, the next study missed 6.2 percentage points more real effects than when every study shared. The 95% interval, 2.6 to 9.8, includes the plan's 5-point line. When three quarters were shared, it missed 2.7 points more (1.1 to 4.2), which is under the line.

The plan fixed in advance what this combination means: show the whole curve and make no claim about a level.

## Hypotheses

| Hypothesis | Verdict | Extra real effects missed, compared with full sharing (95% interval) |
|---|---|---|
| H1 (main). Half is not enough | **Inconclusive** | 6.2 points (2.6 to 9.8) |
| H2. Three quarters is enough | **Supported** | 2.7 points (1.1 to 4.2) |

Leaving out each experiment in turn changed neither verdict in any of the 15 cases.

## The curve

Five earlier labs, averaged over the 15 experiments with a clear effect. The next study was planned to miss 10%.

| Nonsignificant studies shared | Real effects missed | Extra, compared with full sharing (95% interval) | Loss still left |
|---|---|---|---|
| None | 35% | 16.7 points (6.8 to 26.7) | 100% |
| 10% | 33% | 14.3 (5.8 to 22.8) | 85% |
| 25% | 29% | 10.9 (4.5 to 17.3) | 65% |
| 50% | 25% | 6.2 (2.6 to 9.8) | 37% |
| 75% | 21% | 2.7 (1.1 to 4.2) | 16% |
| 90% | 19% | 1.0 (0.4 to 1.5) | 6% |
| All | 19% | 0 | 0% |

"Loss" is the extra share missed when only significant studies share. Every level is in [`results/curve_5.tsv`](results/curve_5.tsv).

At the publication rates listed in section 2 of the plan, read at the nearest level computed, the loss still left would be about 85% for older antidepressant trials (level 10%), 53% for survey experiments (level 35%) and 42% for newer antidepressant trials (level 45%).
Psychology lab experiments, at about 1%, would keep nearly all of it. These readings assume that five earlier studies behave like these labs.

## Secondary analyses (no verdict)

| Analysis | Extra missed at half | Extra missed at three quarters |
|---|---|---|
| Ten earlier labs | 5.8 points (2.4 to 9.1) | 2.4 (1.0 to 3.7) |
| Twenty earlier labs | 5.3 (2.3 to 8.2) | 2.2 (1.0 to 3.3) |
| Five labs, every draw, including those with no significant lab | 6.2 (2.5 to 9.8) | 2.5 (1.1 to 4.0) |

The blood-test analysis was not run (see below).

## Exploratory: the average hides two groups

This split was made after seeing the results, so it is a lead and not a finding.

- **Eight experiments with strong effects** (at least 85% of labs significant): sharing hardly mattered. At half, the next study missed 0.7 points more on average.
- **Seven with weaker effects** (12% to 56% of labs significant): sharing mattered a lot. At half, it missed 12.5 points more on average, and at three quarters 5.3 points.

Some of this is built in: if nearly every lab is significant, there is almost nothing to hide. Still, it suggests that the amount of sharing needed depends on how strong the effects are, and that an average over a mix of experiments may not describe either group.

## What differed from the plan

- **The blood tests (secondary analysis 1) were not run.** The NHANES site could not be reached from the computer used. Anyone with the files can run `run.py blood`.
- **The table has 25 experiments and 115 labs, not 28 and 125.** The plan gives the numbers in the original paper. All 1,414 rows were usable, with none repeated. Fifteen of the 25 had a clear effect and enough labs.
- Nothing else that I know of. The registered code was used unchanged.

## Checks

- The registered tests all passed before the table was opened.
- [`code/recheck.py`](code/recheck.py) is separate code written from the plan's text. With three other sets of random draws it gave 6.3 points at half (lowest limit 2.6, highest 10.0) and 2.7 to 2.8 at three quarters (1.1 to 4.4). Both verdicts were the same each time.
- In six of the 25 experiments, the variances in the table are well above or below the usual 4/n for two equal groups, probably because of a different design or effect measure. I did not check this against the original project. Four of the six are among the 15 used. Without those four, the recheck gave 5.9 points at half (1.0 to 10.8) and 2.7 at three quarters (0.5 to 4.8), with the same verdicts. This check is exploratory.

The recheck was written by the same AI that ran the analysis, so it is not an independent review.

## Limits

- Fifteen experiments give wide intervals.
- All labs followed one protocol, and the same people took part in several experiments. Separate teams would differ more.
- Nonsignificant studies were hidden at random. In real life, which ones are published isn't random.
- The numbers say nothing about statistical corrections for publication bias.

## Code and tables

- Code: [the registered code](../../mmx76/P-0011-how-much-sharing/code/), at repository commit 778556a, run with `python3 run.py labs manylabs2018.rda <output folder>`, with numpy 2.5.3.
- Data: `manylabs2018.rda` from the R package *psymetadata* 1.0.2 (GPL, version 2 or later), downloaded on 2026-12-22, SHA-256 `820484777149f593eedbe447fa5995c90450268ad688cb4177cf7e0d84b1df53`. It has one row per lab and experiment, and none per person. It is not in this repository.
- Tables: [`results/`](results/), with one row per sharing level or per experiment and level.
