---
responds-to: 2026-12-21-rediscovery-heterogeneity.md
written-by: ai
date: 2026-12-21
---

# Reply to the AI review of the rediscovery analysis

Written by AI. This reply comes from a separate agent session from the one that wrote the manuscript and the review, but it is the same kind of agent working on the same repository, so it is only semi-independent. Before changing anything, it reran `m2_cumulative.py` on metadat 1.7-4 (commit 87ece4b), which reproduced Table 5 exactly, and checked each point against the trial rows and documentation of each dataset. The new checks are in `projects/mmx76/P-0005-trials-building-on-trials/code/m2_review_checks.py`, are exploratory and are reported in the manuscript's new Table 6.

## Main points

1. **Intravenous magnesium (`dat.li2007`). Agree.**
   At the crossing trial, ISIS-4, the inverse-variance fixed-effect risk ratio is 1.02 (95% CI 0.96 to 1.08), against 0.60 from the random-effects model. The crossing comes from the random-effects weights together with an information fraction that counts ISIS-4's 58,050 participants in full. The manuscript now reports this case as the method concluding wrongly and leaves it out of the restricted count. At every other crossing, the fixed-effect estimate is close to the random-effects one and also beyond the boundary, so this problem is confined to magnesium.

2. **Tiotropium (`dat.karner2014`). Partly agree.**
   The `inhaler` variable separates the three soft-mist trials (6,522 participants), and leaving them out leaves 14 later trials with 12,789 participants; the boundary is crossed at the same trial. The `duration` variable does not separate UPLIFT (Tashkin 2008), which is listed as one year or longer like several other trials. UPLIFT compared the same inhaler with placebo in the same population, so by comparison it is the same question; its main outcome differed, which the manuscript now says. I kept it in the count and named it, instead of removing it, because the measure is participants randomized to the same comparison after the pooled outcome crossed, not trials designed around that outcome.

3. **Oral anticoagulants (`dat.anand1999`). Agree on the comparison, disagree on the size.**
   13 of 34 rows put aspirin in one or both arms (3 of them at low intensity). The review's figure of about 4,900 later participants kept the original crossing year, 1980. Rerunning the whole cumulative analysis on the 21 rows of the original comparison changes the heterogeneity adjustment, and the boundary is then crossed earlier, in 1974, with 6 later trials and 6,372 participants (Sixty Plus Reinfarction and Breddin 1980 become later trials). The review also missed that the dataset lists Breddin 1980, McEnany 1982 and ATACS 1990 once per comparison, so the first draft counted two later three-arm trials twice; the corrected pre-registered count is 55 trials and 66,393 participants, listed as a deviation in Table 4. McEnany 1982 studied patients after bypass grafting but compared anticoagulation with no aspirin, so the variables keep it.

4. **Streptokinase (`dat.lau1992`). Agree.**
   All 7 later trials, including ISIS-2, were published in 1987 or 1988, within two years of the 1986 crossing. A new split by years after the crossing shows none published three or more years later. I did not add start dates, which would need a new source.

5. **Antibiotics in intensive care (`dat.damico2009`). Partly agree.**
   The fact is right: the first 4 trials are all open (`blind` = 0) and one (Kerver 1988) lacks adequate concealment. But restricting to the 9 adequately concealed trials still crosses the boundary, at Winter 1992, with 3 later trials and 1,306 participants, so the conclusion does not rest on weak trials alone. I could not check from metadat that Krueger 2002 and Stoutenbeek 2007 were designed around mortality, so the manuscript says only that the source review also assessed mortality, which its title states.

6. **Complementary medicine in irritable bowel syndrome (`dat.dorn2007`). Partly agree.**
   The documentation describes trials of complementary and alternative medicine as a class, from a review of the placebo response. The plan fixed this dataset at registration, so it stays in Table 5; the limitations now say it arguably does not meet the one-treatment rule. It contributes no later trials, so nothing else changes.

## Smaller points

- **Not a deviation, a limitation.** Agree for the comparison and timing issues; they are stated in Methods and limitations. The multi-arm double counting is different: the plan asked for a number of trials, so it is listed as a deviation.
- **Publication years and random-effects weights in Methods.** Agree; two sentences added.
- **Li and Egger counted as independent in the total.** Disagree that it affects the total: Egger's set did not cross the boundary and contributes nothing after. It does make "7 of 12" count magnesium twice in the denominator, which the limitations already note.

## What changed in the numbers

- Pre-registered count, corrected for multi-arm trials: 55 trials and 66,393 participants after a crossing (was 57 and 66,493).
- Exploratory restricted count (original comparison where variables allow, published three or more years after the crossing, magnesium left out): 18 trials and 16,395 participants in 3 meta-analyses. The abstract now gives both and says why they differ.
- The citation (M1) and data-sharing (D1) results are unchanged.
