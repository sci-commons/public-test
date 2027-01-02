# Results: Choosing health measures on a fixed budget to predict ten-year mortality

Question: [P-0018](../../../priorities/P-0018.md), "For a given budget and fixed outcome, what data should be collected to maximally explain the outcome?" This is the second study of that question. [The first](../P-0018-mri-worth-it/RESULTS.md) is about brain scans.

Plan: [PREREGISTRATION.md](PREREGISTRATION.md), merged before the death records were downloaded.

## In short

**The question.** A health study can ask people questions, examine them, or draw blood. When every study gets the same money, which tells the most about who dies within ten years?

**How we tested it.** We imitated studies that cost the same, using NHANES, the US national health survey. Each study was drawn from people surveyed from 1999 to 2004, and tested on 6,049 other people surveyed from 2005 to 2008.

**What we found.**

- **Health questions clearly beat an exam.** With $1,000,000, questions and blood tests were too close to call.
- **Questions paid off in a small study.** With $100,000, they beat spending the same money on more people.
- **Blood tests look like the next thing to add,** from about $200,000 up. They clearly added to what the questions told. With $1,000,000 they also came out ahead of adding an exam, though not for sure.
- **The exam added little.** Once a study had asked its questions, no budget showed a clear gain from it.
- **This is about death from any cause.** With rarer outcomes, such as death from heart disease or stroke, extra data made small studies worse.

![Share explained by eight kinds of study. With $100,000: basics alone 13.2%, exam 12.0%, blood tests 14.3%, questions 16.6%, questions and blood tests 17.2%, everything 17.4%. With $1,000,000: basics alone 16.2%, exam 17.4%, blood tests 21.7%, questions 22.9%, questions and blood tests 24.6%, everything 25.0%.](results/figure-1.svg)

**Figure 1.** How much of who dies within ten years each study explains, for the same money. Every study also knows the basics: age, sex, education, income and whether a person lives with a partner. Studies that ask health questions are in blue. 0% means no better than giving everyone the same chance of dying, and nobody gets close to 100%.

**An example.** Pick two people at random, one who died within ten years and one who didn't. A $1,000,000 study that knows only the basics gives the one who died the higher risk 81% of the time. With an exam it is 82%, with blood tests 84%, and with questions 85%. With questions and blood tests it is 86%.

## The three predictions

Each compares two studies that cost the same. The gain is the share explained by the first minus that of the second, in percentage points. The 95% interval is the range that the real gain is likely to be in.

| | Prediction | Compared with | Gain (95% interval) | Verdict |
|---|---|---|---|---|
| **H1** | Ask health questions first, with $1,000,000 | an exam | 5.5 (3.4 to 7.6) | |
| | | blood tests | 1.2 (-1.2 to 3.6) | **Unclear** |
| **H2** | Questions pay off with $100,000 too | the basics alone, with more people | 3.2 (1.8 to 4.6) | **Supported** |
| **H3** | Add blood tests next, with $1,000,000 | questions alone | 1.6 (0.3 to 3.0) | |
| | | questions and an exam | 1.1 (-0.3 to 2.5) | **Unclear** |

H1 and H3 each needed both of their comparisons to hold. In both, one held and the other leaned the same way without being sure.

![The five comparisons with 95% intervals. Three are clearly above zero. Questions over blood tests, and blood tests over an exam as the next step, include zero.](results/figure-2.svg)

**Figure 2.** The gain from the first study over the second. Dots are estimates and lines are 95% intervals. Blue means that the whole interval is above zero.

**How much could we have missed?** Questions could be better than blood tests by up to 3.6 points, or worse by up to 1.2. As the next step, blood tests could be better than an exam by up to 2.5 points, or worse by up to 0.3.

The plan warned of this. When we made up data in which H1 and H3 were true, each still came out unclear in a third of the surveys.

## What the budget changes

Everything in this section and the next is an estimate, without a verdict.

![Gains by budget. On top of the basics, questions have the highest estimate at every budget from $50,000 to $1,000,000, then blood tests, then the exam. On top of the questions, blood tests gain 0.6 to 2.5 points and the exam between -0.9 and 0.5.](results/figure-3.svg)

**Figure 3.** What each kind of data gains over spending the same money on more people. Left: on top of the basics. Right: on top of the questions. Lines are 95% intervals. Each table and figure imitates its own set of studies, so the same gain can differ by 0.1 or 0.2 points from one place to another.

| The gain is clear from | On top of the basics | On top of the questions |
|---|---|---|
| **Questions** | $100,000 | |
| **Blood tests** | $100,000, only just | $200,000 |
| **Exam** | $1,000,000 | none of the budgets |

- **In a small study, questions came out ahead of blood tests too,** by 2.3 points with $100,000 (1.3 to 3.3).
- **In a small study, the exam cost more than it gave.** It explained less than spending the money on more people, by 1.2 points with $100,000 (0.6 to 1.8) and 2.2 with $50,000 (1.5 to 2.8).
- **With $50,000, little else is steady.** Such a study has about 100 people. Questions gained 0.8 points (-0.8 to 2.4). Adding blood tests to them gained 2.5 more (1.3 to 3.6), but won in only half of the imitated studies. That gain was no longer clear with $100,000.

## What the prices change

**Questions were always on the list.** We tried 81 sets of prices at both budgets. Every time, the study with the highest estimate had asked health questions.

| Budget | The highest estimate, over 81 sets of prices |
|---|---|
| **$100,000** | Questions and blood tests in 62, everything in 10, questions alone in 6, questions and an exam in 3 |
| **$1,000,000** | Everything in all 81, but the exam's part of that was under 1 point |

- **Blood tests can be expensive and still pay, in a large study.** With $1,000,000, adding them to the questions was clearly worth up to $200 a person, twice our main price. The estimate stays positive up to $800 and is negative at $1,600. With $100,000, the gain was clear only when they were free.
- **Blood tests did better than questions in 12 of the 81 sets,** all with $100,000. In these, each person cost $1,000 to recruit.
- **Don't lean on which small study comes out on top.** With about 170 people and 43 measures, the answer depends on how the numbers are analyzed (see below).

## Other outcomes and choices

These are the plan's checks. Each number is a gain in percentage points, with its 95% interval. Bold means that the whole interval is on one side of zero. H2 is with $100,000, and the rest with $1,000,000.

| | H1: questions over an exam | H1: questions over blood tests | H2: questions over more people | H3: blood tests added to questions | H3: blood tests over an exam, added to questions |
|---|---|---|---|---|---|
| **The main test** | **5.5** (3.4 to 7.6) | 1.2 (-1.2 to 3.6) | **3.2** (1.8 to 4.6) | **1.6** (0.3 to 3.0) | 1.1 (-0.3 to 2.5) |
| Prices that are worst for questions | **5.4** (3.3 to 7.5) | 1.0 (-1.4 to 3.5) | **3.0** (1.8 to 4.3) | **1.8** (0.4 to 3.1) | 1.2 (-0.3 to 2.6) |
| Blood tests as the labs reported them | **5.5** (3.4 to 7.6) | 1.2 (-1.2 to 3.7) | **3.2** (1.8 to 4.6) | **1.6** (0.4 to 2.9) | 1.1 (-0.3 to 2.5) |
| No walking question | **4.4** (2.3 to 6.5) | 0.1 (-2.1 to 2.4) | **2.2** (0.8 to 3.6) | **1.9** (0.6 to 3.2) | 1.3 (-0.1 to 2.8) |
| Every exam and blood measure also squared | **5.4** (3.3 to 7.5) | 1.4 (-0.9 to 3.8) | **3.2** (1.8 to 4.6) | 1.4 (-0.2 to 3.0) | 0.7 (-0.9 to 2.3) |
| Only people with every measure | 2.2 (-0.6 to 5.0) | -1.2 (-4.5 to 2.0) | 1.0 (-0.8 to 2.7) | **2.1** (0.2 to 4.1) | 1.7 (-0.5 to 3.8) |
| Death within five years, 2009 to 2014 | 3.0 (0.0 to 6.0) | -1.4 (-4.7 to 2.0) | **-4.3** (-7.6 to -1.0) | **2.5** (0.6 to 4.3) | **2.4** (0.1 to 4.6) |
| Death from heart disease or stroke | 1.6 (-2.6 to 5.8) | -0.5 (-4.3 to 3.3) | **-9.1** (-13.9 to -4.3) | -0.8 (-2.8 to 1.2) | 0.1 (-2.6 to 2.7) |

The last three rows change who is studied or what counts as the outcome. C-reactive protein is left out of the check in 2009 to 2014, because it wasn't measured after 2010. In that row, the interval of 3.0 starts just below zero.

- **Questions led the exam in all seven checks,** and clearly in four.
- **Questions and blood tests stayed too close to call.** Blood tests led in three checks. Without the question on trouble walking, the questions' lead all but disappeared.
- **Blood tests added to the questions in six of seven checks,** and clearly in five.
- **Questions in a small study held up in four checks.** The gain wasn't clear among people with every measure, and it turned into a loss for the two rarer outcomes.
- **People with every measure are healthier.** Keeping only them drops a quarter of the people, who died almost twice as often as the rest.

**Rarer outcomes need care.**

- **Questions hurt small studies in both checks with fewer deaths.** A $100,000 study with questions sees about 27 deaths from any cause within ten years. It sees only about 12 within five years, and about 8 from heart disease or stroke. These checks also changed the outcome or the survey years, so we can't say how many deaths are enough.
- **Some small studies go very wrong.** For death within five years, questions still won in 65% of the imitated studies, so large losses pull the average down. For heart disease and stroke they won in only 43%.
- **For heart disease and stroke, nothing beat the basics on average,** even with $1,000,000. The basics explained 4.5%, blood tests 4.4% and questions 3.8%. This comparison is exploratory.

## How far to trust this

- **A second AI agent computed the main numbers again.** It wrote its own code from the plan alone, without seeing ours or our results. It counted the same people and deaths, and reached the same three verdicts. The gains differ by at most 0.5 points (`results/second-calculation.tsv`).
- **It also found a gap in the plan.** To avoid chasing noise, each study plays down its measures, and chooses how much. The plan doesn't say from what range. Our code, locked with the plan, doesn't let a study choose very little. When the second agent allowed that, some small studies with many measures did very badly: with $100,000, questions and blood tests explained 9% on average, not 17%. The verdicts didn't change, and neither did anything at $1,000,000.
- **One small study can be unlucky.** With $100,000, most studies with questions explained between -4% and 23% (the middle 95%), against 8% to 16% for the basics alone. Questions still did better in 87% of them.

**What this doesn't cover.**

- **Illnesses that people can't feel.** People often know when they are ill, which may be why questions predict death. For other outcomes, blood tests may come first.
- **Newer measures.** Genes, wearables, scans and large protein panels aren't here. Neither are grip strength and walking speed.
- **How to live longer.** A measure can predict death without causing it.
- **People who refuse a needle.** Everyone here agreed to an exam, and about 95% have blood results. If asking for blood puts people off, blood tests are worth less than we found.

## What this means for a study

1. **For death from any cause, start with health questions.** Ours take about 15 minutes: how people rate their health, smoking, past diagnoses, trouble walking, and their height and weight.
2. **Add blood tests** from about $200,000 up.
3. **Add a basic exam last,** or if you need it for something else.
4. **If you expect few cases,** extra data may not help a small study. Spend the money on people.

## The people

| Surveyed | Role | Examined, aged 40 to 79 | Matched to death records | Died within ten years |
|---|---|---|---|---|
| 1999 to 2004 | Studies are drawn from them | 7,972 | 7,959 | 1,363 (13.0%) |
| 2005 to 2008 | Every study is tested on them | 6,050 | 6,049 | 958 (11.5%) |
| 2009 to 2014 | The later check | 10,121 | 10,098 | 576 within five years (4.6%) |

The percentages are weighted, so that the people count as the US population of that age.

## What differed from the plan

- **Nothing in the analysis.** The locked code ran unchanged. It was stopped once by a time limit, and went on from there with the same code and random numbers.
- **One exploratory check was added** after seeing the results (`code/extra.py`). It looks at how often small studies go wrong, at how little a study may play down its measures, and at heart disease and stroke against the basics alone.
- **Details that the plan left out** and the locked code settles: how much measures are played down (a ridge penalty from 1 to about 30,000), and which ten blood tests are logged (alkaline phosphatase, AST, ALT, GGT, bilirubin, urea nitrogen, creatinine, HbA1c, C-reactive protein and white cells). Heart disease means coronary disease, angina or a heart attack.

## Code and tables

| File | What it holds |
|---|---|
| `results/tests.tsv`, `verdicts.tsv` | The three predictions |
| `results/designs.tsv`, `estimates.tsv` | All eight studies at both budgets, with how much they vary and the C statistic (the 81% to 86% in the example), and more comparisons between them |
| `results/by_budget.tsv`, `curves.tsv`, `prices.tsv`, `blood_price.tsv` | Budgets and prices |
| `results/heart.tsv`, `later_years.tsv`, `complete_people.tsv`, `blood_as_measured.tsv`, `without_walking.tsv`, `squares.tsv`, `prices_against_questions.tsv` | The checks |
| `results/extra.tsv`, `complete_counts.tsv` | The exploratory check, and how many people have every measure, from `code/extra.py` |
| `results/second-calculation.tsv` | The two calculations side by side, from `code/side_by_side.py`. The second agent's code is in `code/second/` |
| `results/counts.tsv`, `matched.tsv` | People and deaths |

To run it, use `code/download.py DATA --deaths`, then `analyze.py`, `extra.py` and `figures.py`. No table has a row for a person.

**Data.** National Center for Health Statistics: NHANES 1999 to 2014, and the 2019 public-use linked mortality files. The analyses and conclusions are ours, not those of NCHS.

## Who did what

**Human contributor:** chose the question, said yes to a second plan for it, and submitted the plan. They haven't checked these results yet.

**AI:** designed and ran the analysis, computed the main numbers twice, and wrote the code and this page.

Written by: AI (Claude, for the account that opens the pull request).

Contributor: mmx76
