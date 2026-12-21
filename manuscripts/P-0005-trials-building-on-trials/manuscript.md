# Do new randomized trials build on earlier trials of the same treatment? A pre-registered study of registered trials and cumulative meta-analyses

*Written by AI (Claude) from the pre-registered plan, with no human author.*
*No number here has yet been re-derived by a person; see Use of AI.*

## Abstract

Every new randomized trial asks people to accept a treatment whose effect is uncertain, so it should start from what earlier trials already found.
Earlier studies of hand-picked meta-analyses found that trial reports cite about a fifth of the earlier trials of the same question, and that trials continue after the pooled evidence is settled [@robinson2011; @fergusson2005; @lau1992].
Here, we asked whether these patterns hold for trials registered on ClinicalTrials.gov, using a sample built by rule rather than by hand, and we measured how many trials and participants followed a settled cumulative meta-analysis.
We linked 31,471 randomized trials to their earliest results report and its reference list in OpenAlex, and grouped trials that share an intervention and a condition term in the registry.
Before testing citation, a blinded rater judged 200 random pairs of grouped trials, and only 30% studied the same question, so all citation results are exploratory, as the plan required.
Among the 60 pairs that did study the same question, the later report cited the earlier trial in 4 (6.7%; 95% bootstrap CI 1.7% to 13.3%).
Across all 11,788 reports with at least three earlier grouped trials, the median report cited 2.3% of them and 46% cited none.
In 12 published meta-analyses, the cumulative evidence crossed a sequential monitoring boundary in 7, and 55 trials with 66,393 participants were published in later years.
Most of these trials tested a different comparison, were probably enrolling before the crossing, or followed a crossing that a fixed-effect analysis did not support; in exploratory checks, 18 trials of the original comparison with 16,395 participants were published three or more years after a crossing, in 3 of the meta-analyses.
Registry terms are too coarse to define which trials belong to the same question, so measuring whether trials build on earlier evidence at scale needs trial-to-question links curated by systematic reviewers.

## Introduction

Randomized trials are the main way medicine learns whether a treatment works.
Each trial is meant to answer a question that earlier trials left open, and a trial that repeats an answered question exposes participants to an inferior treatment for no gain [@chalmers2009].
For this to work, investigators need to know what earlier trials found, and the report of a new trial should show that they did.

However, there is evidence that trials often do not build on earlier ones.
Robinson and Goodman examined 1,523 trials in 227 meta-analyses published up to 2004 and found that a trial report cited a median of 21% of the earlier trials it could have cited, a median of 2 trials, regardless of how many were available [@robinson2011].
In 64 trials of aprotinin in cardiac surgery, the pooled effect on transfusion was clear by the 12th trial, yet trials continued for a decade [@fergusson2005].
Cumulative meta-analyses of treatments for myocardial infarction showed several treatments to be effective years before textbooks and later trials reflected it [@lau1992].

These estimates come from meta-analyses that people chose by hand, and from trials published before trial registration and results linking became routine.
ClinicalTrials.gov now links many registered trials to their published reports, either because the sponsor added the link or because the registry found the trial's NCT number in a PubMed abstract [@huser2013].
Open bibliographic indexes such as OpenAlex expose the reference lists of those reports [@priem2022].
To our knowledge, no study has used these links to measure the citation of earlier trials in a sample defined entirely by rule.

Here, we pre-registered a study with two measures.
The first, forgetting, is the prior research citation index of Robinson and Goodman: the share of earlier trials of the same question that a new report cites.
The second, rediscovery, is the number of trials and participants that followed the point at which a cumulative meta-analysis crossed a pre-set monitoring boundary.
We also described how often trials say they will share individual participant data.
Contrary to our expectations, the main obstacle was not the citation data but the definition of a question: most trials that shared registry terms were not trials of the same question, so the citation analyses could only be exploratory.
Within the few pairs a rater confirmed, citation was rarer than in the earlier hand-picked samples.

## Methods

### Pre-registration and deviations

The plan was registered on 2026-12-20 before any reference list or citation outcome was read (`projects/mmx76/P-0005-trials-building-on-trials/PREREGISTRATION.md`).
All analyses below follow it, and every deviation is listed in Table 4.
The plan's own rules decided how the citation results are labelled: because fewer than half of the validated pairs studied the same question, every citation result is exploratory.
The rediscovery and data-sharing analyses were planned as descriptive and exploratory from the start.

### Data

We downloaded ClinicalTrials.gov records once through its public API (version 2) on 2026-12-21, between 06:21 and 06:24 UTC.
The query selected interventional trials with randomized allocation, a primary purpose of treatment or prevention, and at least one reference of type RESULT (added by the sponsor) or DERIVED (added by the registry from an NCT number in a PubMed abstract).
We looked up every PubMed ID of those references in OpenAlex on the same day and kept each work's publication date and reference list [@priem2022].
For rediscovery, we used 12 meta-analysis datasets from the metadat collection, version 1.7-4 [@metadat], fixed by rule in the plan.

### Trials, reports and questions

A trial was eligible if it had at least one intervention and one condition MeSH term from the registry's derived browse lists, after removing 22 intervention terms that name a comparator, a vehicle or a general kind of treatment (for example Sodium Chloride, Standard of Care and Control Groups; the full list is in the plan).
Its report was the earliest-published RESULT or DERIVED reference dated on or after the trial's primary completion date, or its start date if none was given.
A question was one intervention term paired with one condition term, and terms that mapped to more than 1,000 eligible trials were dropped as too broad.
A report was an index report if, for at least one of its questions, at least 3 other trials had reports published at least 365 days earlier; those trials were its citable trials, each counted once.
A citable trial needed a different NCT number and a different report.
Index reports with fewer than 10 references in OpenAlex were excluded, so that a missing reference list would not read as no citations.

### Validation of questions

Before any citation outcome was computed, we drew 200 index-citable pairs at random (seed 5005).
A rater saw both registry records (title, conditions, ages and arms) and the title of each chosen report, and did not see whether one report cited the other.
A pair counted as the same question if a systematic review of the shared treatment for the shared condition would include both trials.
The rater also judged whether each chosen report was the trial's main results report rather than a protocol, a secondary analysis, a review or a commentary.
As the plan allowed, the first rater was an AI model working from the written rubric; the plan's independent human rating of 50 of these pairs has not yet been done.
The plan fixed three outcomes in advance: at least 70% same question, the citation analysis is confirmatory; 50% to 70%, it uses a corrected estimate; under 50%, all citation results are exploratory.
If fewer than 80% of reports were main results reports, the citation results would also be labelled as resting on imprecise report matching.

### Citation outcomes and hypotheses

A pair's outcome was whether the index report's OpenAlex reference list contained any qualifying report of the citable trial published at least 365 days before the index report, matched by OpenAlex work identifier.
The prior research citation index (PRCI) of an index report was the share of its citable trials that it cited.
H1 stated that reports cite fewer than half of the earlier trials of the same question, tested by the median PRCI with a 95% confidence interval from a cluster bootstrap over questions (2,000 replicates, seed 5005).
Because the validation fell below 70%, the plan made the share of validated same-question pairs that were cited the main H1 estimate.
H2 and H3 used a mixed-effects logistic regression of the pair outcome on the number of citable trials (log base 2) and the publication year, adjusted for trial phase, an industry lead sponsor and the number of references in the report (log base 2), with random intercepts for the index report and the question [@bates2015].
Models were fitted with lme4 1.1-35.1 using its faster approximation (nAGQ = 0), because a Laplace fit of the main model had not finished after 20 minutes and was stopped.
A pair's question was the shared question with the most citable trials.
H4 compared, within index reports, citation of the largest earlier trial by enrolment with the report's own PRCI, using a paired Wilcoxon signed-rank test.
H2 to H4 were adjusted together with the Holm method; H1 was not adjusted.
Six sensitivity analyses repeated H1 and H2: at least 5 citable trials (S1), no one-year lag (S2), questions whose terms each map to at most 200 trials (S3), drug and biological trials only (S4), index reports with a single shared question (S5), and trials with exactly one intervention term (S6).

### Rediscovery

For each of the 12 meta-analyses, we ordered trials by year and ran a cumulative DerSimonian-Laird random-effects meta-analysis of the log risk ratio, adding 0.5 to every cell of a trial with a zero cell [@dersimonian1986].
The evidence was concluded at the first trial after which the cumulative Z statistic crossed a two-sided Lan-DeMets O'Brien-Fleming boundary at alpha 0.05 [@lan1983], with information measured as accrued participants over a heterogeneity-adjusted required information size for a 20% relative risk reduction at the pooled control event rate with 80% power [@wetterslev2008].
The evidence was also concluded, for futility, when accrued participants reached the required information size without crossing.
The outcomes were the number of trials, and of participants, published in a later year than the trial at which the evidence was concluded.
The boundary used publication years, which do not show when a trial started.
It also used DerSimonian-Laird weights, which with high heterogeneity give many small trials more weight than one large trial, while the information fraction counts every participant.

### Checks of the rediscovery count added after review

After an AI review of the first draft (in `reviews/ai/` beside this manuscript), we added four checks of the rediscovery count; none was in the plan, and all are exploratory (code in `m2_review_checks.py`).
First, where metadat variables identify the original comparison, we reran the cumulative analysis on those trials alone: for oral anticoagulants, high- or moderate-intensity anticoagulation with no aspirin in either arm, and for tiotropium, the dry-powder inhaler.
Second, for antibiotics in intensive care, we reran it on the trials with adequate allocation concealment.
Third, at each crossing we computed the inverse-variance fixed-effect risk ratio, to see whether the crossing depended on the random-effects weights.
Fourth, we split later trials into those published one or two years after the crossing year, which were probably already enrolling, and those published three or more years after it.
In all of these counts, a multi-arm trial listed once per comparison was counted once, with each shared arm counted once.

### Data sharing

Among eligible trials, we described the share whose registry record says it plans to share individual participant data, by start year.

## Results

### Sample

Of 76,443 downloaded records, 75,984 had a RESULT or DERIVED reference with a PubMed ID, and 38,543 of these had both an intervention and a condition term after the comparator exclusions.
OpenAlex held a dated record for 80,831 of their 81,033 PubMed IDs (99.8%).
After requiring a report dated on or after primary completion, 31,471 trials were eligible (Table 1).
One condition term, Diabetes Mellitus, Type 2, mapped to more than 1,000 trials and was dropped; no intervention term did.
The 31,471 trials formed 48,025 questions, of which 4,303 held at least 4 trials.
There were 11,788 index reports with a median of 12 citable trials, after 360 were excluded for having fewer than 10 references, giving 294,613 index-citable pairs.

### Most grouped trials did not study the same question

The rater judged 60 of the 200 random pairs (30%) to study the same question (Table 2).
In about two thirds of the pairs judged not the same question, the shared treatment was given the same way in every arm of at least one trial, so that trial randomized something else.
Most of the rest paired different populations or conditions that a review would not combine.
Of the 400 chosen reports, 283 (70.8%) read as the trial's main results report, 109 did not and 8 were unclear.
Under the plan's rules, all citation results are therefore exploratory and rest on imprecise report matching.

### Reports rarely cited earlier trials

Within the 60 validated same-question pairs, the index report cited the earlier trial in 4 (6.7%; 95% bootstrap CI over pairs 1.7% to 13.3%).
This is the plan's main H1 estimate, and its upper limit is below 0.50.
Across all 11,788 index reports, the median PRCI was 0.023 (95% CI over questions 0.010 to 0.031), the mean was 0.118, and 46.4% of reports cited none of their citable trials (Table 3).
The median number of earlier grouped trials cited was 0 for reports with 3 to 9 citable trials and 1 for reports with 10 or more, so the number cited barely grew with the number available.

In the mixed-effects model, each doubling of the number of citable trials was associated with lower odds that a given earlier trial was cited (odds ratio 0.72, 95% CI 0.70 to 0.74; Holm-adjusted p < 0.001).
Each later publication year was associated with slightly lower odds (odds ratio 0.95 per year, 95% CI 0.94 to 0.96; Holm-adjusted p < 0.001).

The largest earlier trial was cited by 17.5% of index reports, against a mean PRCI of 11.8%, but the paired signed-rank test found no difference (Holm-adjusted p = 0.41).

All six sensitivity analyses gave a median PRCI of 0.042 or lower and an upper confidence limit far below 0.50 (Table 3).
The odds ratio per doubling of citable trials ranged from 0.57 to 0.73 across them.
The odds ratio per year ranged from 0.95 to 0.97, except among index reports with a single shared question (S5), where it was 1.00 (95% CI 0.99 to 1.01).

### Trials continued after a boundary crossing in fewer cases than the raw count suggests

In 7 of the 12 meta-analyses, the cumulative evidence crossed the monitoring boundary; no meta-analysis reached its required information size without crossing (Table 5).
In all 7, the pooled risk ratio favoured the treatment when the boundary was crossed (for complementary medicine in irritable bowel syndrome, the outcome was response, so its risk ratio above 1 favoured treatment).
In 5 of the 7, trials were published in later years: 55 trials with 66,393 participants in all, from the meta-analyses of tiotropium, streptokinase, oral anticoagulants, intravenous magnesium and topical antibiotics (Table 5).
The first draft reported 57 trials and 66,493 participants because it counted two three-arm trials in the oral anticoagulant set once per comparison.
In two meta-analyses (acupoint stimulation for nausea and complementary medicine in irritable bowel syndrome), the boundary was crossed only at the last trial.

The exploratory checks showed that the total mixes different situations (Table 6).
For intravenous magnesium (Li), the boundary was crossed when ISIS-4, with 58,050 participants, was added, but the fixed-effect risk ratio at that point was 1.02 (95% CI 0.96 to 1.08).
The crossing therefore came from random-effects weights that let 13 mostly small earlier trials outweigh ISIS-4, and the 7 later trials, including MAGIC with 6,213 participants, followed a conclusion the method reached wrongly rather than a settled question.
At every other crossing, the fixed-effect estimate was close to the random-effects estimate and also beyond the boundary.
For streptokinase, all 7 later trials, including ISIS-2 with 17,187 participants, were published within two years of the crossing in 1986, so they were probably enrolling before it.
For oral anticoagulants, 13 of the 34 rows compared an anticoagulant with aspirin or added an anticoagulant to aspirin, 3 of them at low intensity.
With only trials of the original comparison, the boundary was crossed earlier, in 1974, and 6 later trials with 6,372 participants followed, all published six or more years after it.
For tiotropium, leaving out the three trials of the soft-mist inhaler left 14 later trials with 12,789 participants.
Of these, 5,993 were in UPLIFT (Tashkin 2008), which compared the same treatment with placebo but whose main outcome was the decline in lung function rather than exacerbations.
For topical plus systemic antibiotics, the boundary was crossed after 4 small open trials, one of them without adequate allocation concealment, but with only the 9 adequately concealed trials it was still crossed, one year later, and 3 later trials with 1,306 participants followed.

Counting only trials of the original comparison published three or more years after a crossing, and leaving out intravenous magnesium, 18 trials with 16,395 participants followed a crossing, in three meta-analyses: 6 trials with 6,372 participants for oral anticoagulants, 7 with 8,530 for tiotropium (5,993 of them in UPLIFT) and 5 with 1,493 for antibiotics in intensive care.

### Plans to share participant data became more common

Of the 31,471 eligible trials, 3,756 (11.9%) said they planned to share individual participant data, 6,166 (19.6%) said they did not, 1,487 (4.7%) were undecided and 20,062 (63.7%) gave no answer.
The share that planned to share rose from 4.6% of trials that started in 2009 or earlier, when few records had this field, to 16.5% of those that started in 2016 and 28.8% of those that started in 2020, and was 23% to 25% for trials that started from 2021 to 2023.

## Discussion

We set out to measure, at the scale of a trial registry, whether new randomized trials build on earlier trials of the same treatment.
Two findings stand out.
First, registry terms are not a usable definition of a trial question: only 30% of trials grouped by a shared intervention and condition term would be combined by a systematic reviewer.
Second, where a rater confirmed that two trials studied the same question, the later report cited the earlier trial in only about one pair in fifteen, and in the whole sample the median report cited at most one earlier grouped trial, however many existed.

The low citation rates agree in direction with earlier work and are lower in size.
Robinson and Goodman found a median of 21% in meta-analyses up to 2004 [@robinson2011], and the median here was 2.3% in the full sample and 6.7% of validated pairs.
Part of the gap is likely due to how the samples were built: a meta-analysis gathers trials a reviewer judged comparable, whereas our groups held many trials that were not, which lowers the share cited.
The validated estimate removes that dilution but rests on 60 pairs, and its interval runs to 13%.
The finding that the median number cited stays at one or fewer whatever the number available is close to the median of 2 that Robinson and Goodman reported, and suggests that the number of trials cited does not grow with the evidence.
Robinson and Goodman saw citation rise over time [@robinson2011], whereas the share cited fell slightly with later publication years here; this may reflect a real change or a change in how completely OpenAlex records reference lists, which we did not test.

The rediscovery results agree with earlier cumulative meta-analyses that trials of an answered comparison can continue for years [@lau1992; @fergusson2005], but they also show that a count of later trials means little until each trial's question is read.
Once trials of other comparisons, trials probably already enrolling and one spurious crossing were set aside, the count fell from 66,393 participants in 5 meta-analyses to 16,395 in 3.
The magnesium case shows the opposite failure: a random-effects analysis that counts information in participants declared a benefit at the moment the largest trial found none, so the trials that followed were correcting the method's conclusion, not repeating a settled one.
Even the remaining trials may have had reasons that the pooled outcome does not show: UPLIFT was designed around the decline in lung function, and the source review of antibiotics in intensive care also assessed mortality, which the infection outcome does not settle.
Publication years are a poor proxy for when a trial started; the start dates that registries now record would answer this directly.
These 12 meta-analyses are well-known teaching examples and are not a sample of trials in general, so the counts show that rediscovery occurs, not how often.

What is the registry approach still for?
It gave a sample of 31,471 trials with dated reports and reference lists in under an hour of downloading, and OpenAlex resolved nearly every report.
The weak link is the step from shared terms to a shared question.
A sample built from trials that systematic reviews have already grouped, for example by linking registry records to the included studies of published reviews, would keep the scale while making the question definition credible.

There are several limitations.
First, the validation used a single AI rater; the plan's independent human rating of 50 pairs has not been done, so agreement is unknown, and the 30% figure could move with a human rater.
Second, only 70.8% of chosen reports read as main results reports, so some pairs compare a secondary paper or a review with an earlier trial, which can lower the measured citation share.
Third, citation was matched by OpenAlex work identifiers; a reference that OpenAlex did not resolve, or that points to a different record of the same paper, counts as not cited, which would also bias the share downward.
Fourth, the rediscovery sample is small and chosen for fame; two of its meta-analyses (intravenous magnesium in myocardial infarction) share most of their trials, and the irritable bowel syndrome set pools different complementary therapies from a review of the placebo response, so it arguably does not meet the plan's rule of one treatment.
Fifth, the checks of the rediscovery count were added after an AI review and were not pre-registered, metadat variables identify the original comparison in only two of the meta-analyses, and the three-year gap used to mark trials that probably started after a crossing is arbitrary.

In conclusion, trial reports in this registry-based sample rarely cited earlier trials of the same treatment, but registry terms grouped mostly different questions, so the citation estimates are exploratory.
In the cumulative meta-analyses, trials of the same comparison did continue after the evidence crossed a boundary, but in fewer cases and with fewer participants than a raw count of later trials suggests.
We recommend that studies of research accumulation at scale define questions from the included-study lists of systematic reviews rather than from registry terms.

## Tables

**Table 1.** Building the citation sample from ClinicalTrials.gov records downloaded on 2026-12-21.

| Step | Trials or reports |
|---|---|
| Randomized treatment or prevention trials with a RESULT or DERIVED reference | 76,443 |
| With a reference that has a PubMed ID | 75,984 |
| With an intervention and a condition term after the 22 comparator exclusions | 38,543 |
| With a report dated in OpenAlex on or after primary completion (eligible) | 31,471 |
| Index reports (at least 3 citable trials, at least 10 references) | 11,788 |
| Index reports excluded for fewer than 10 references | 360 |
| Index-citable pairs | 294,613 |

**Table 2.** Validation of 200 random index-citable pairs by a blinded AI rater (the plan's human check of 50 pairs is pending).

| Judgement | Yes | No | Unclear |
|---|---|---|---|
| Same question (a review would include both trials) | 60 (30%) | 140 (70%) | 0 |
| Index trial's report is its main results report | 147 | 51 | 2 |
| Citable trial's report is its main results report | 136 | 58 | 6 |

**Table 3.** Prior research citation index (PRCI) in the main sample and the six sensitivity analyses.
CIs for the median are 95% percentile intervals from 2,000 cluster bootstrap replicates over questions, and CIs for odds ratios are Wald intervals.
All results are exploratory.

| Sample | Index reports | Pairs | Median PRCI (95% CI) | Mean PRCI | Citing none | Odds ratio per doubling of citable trials (95% CI) | Odds ratio per year (95% CI) |
|---|---|---|---|---|---|---|---|
| Main | 11,788 | 294,613 | 0.023 (0.010 to 0.031) | 0.118 | 46.4% | 0.72 (0.70 to 0.74) | 0.952 (0.944 to 0.959) |
| S1: at least 5 citable trials | 9,461 | 286,694 | 0.028 (0.017 to 0.037) | 0.092 | 43.6% | 0.73 (0.70 to 0.75) | 0.948 (0.941 to 0.956) |
| S2: no one-year lag | 12,820 | 336,207 | 0.027 (0.017 to 0.036) | 0.120 | 44.8% | 0.73 (0.71 to 0.75) | 0.954 (0.947 to 0.960) |
| S3: narrow questions (terms with at most 200 trials) | 5,361 | 63,753 | 0.040 (0.019 to 0.056) | 0.155 | 47.1% | 0.68 (0.64 to 0.71) | 0.967 (0.956 to 0.979) |
| S4: drug and biological trials | 7,757 | 164,386 | 0.042 (0.033 to 0.050) | 0.137 | 41.6% | 0.71 (0.69 to 0.74) | 0.951 (0.943 to 0.960) |
| S5: one shared question | 6,425 | 83,062 | 0.000 (0.000 to 0.000) | 0.148 | 53.5% | 0.57 (0.54 to 0.60) | 0.999 (0.987 to 1.011) |
| S6: one intervention term | 3,351 | 41,836 | 0.000 (0.000 to 0.000) | 0.170 | 54.6% | 0.63 (0.57 to 0.69) | 0.958 (0.940 to 0.976) |

**Table 4.** Deviations from the pre-registered plan.

| Plan | What was done | Why |
|---|---|---|
| Quote ClinicalTrials.gov and OpenAlex terms in dataset notes in `datasets/` before any analysis | Not done; the repository's `datasets/` folder now holds only the restricted and no-AI lists | The repository rules changed after registration; neither source is on either list, and OpenAlex data are CC0 |
| Commit the list of identifiers analysed, the validation ratings and summary tables | Code committed; identifiers, ratings and per-trial tables kept off the repository, and summary tables are in this manuscript | The repository rules now forbid derived tables |
| A person rates 50 of the 200 validation pairs and kappa is reported | Not yet done | Needs a person |
| Report dated by OpenAlex publication date; plan's validation before analysis | Done as planned; the 200 pairs were rated before any citation outcome was computed | None |
| Two-sided Lan-DeMets O'Brien-Fleming boundary at alpha 0.05 | Implemented with alpha/2 spent on each side, the form used by standard software | The plan did not say which of the two common two-sided forms to use |
| Cluster bootstrap resampling questions | Each index report assigned to its question with the most citable trials, and those questions resampled | Index reports can belong to several questions |
| S4, drug and biological interventions only | Trials whose listed interventions are all of type Drug or Biological | The plan did not define it further |
| M2 outcome: number of trials and participants after the conclusion | Multi-arm trials listed once per comparison counted once, with shared arms counted once (55 trials and 66,393 participants after, not 57 and 66,493) | The first draft counted dataset rows as trials |
| Not in the plan | Four checks of the rediscovery count (Methods; Table 6) | Added after an AI review of the first draft; exploratory |

**Table 5.** Cumulative meta-analysis of 12 metadat datasets.
Information fraction is accrued participants over the required information size at the last trial.
Trials and participants after are those published in a later year than the trial at which the boundary was crossed.
The oral anticoagulant set has 34 rows for 31 trials, because three trials are listed once per comparison; its trials and participants after count each trial and arm once.

| Meta-analysis (outcome) | Trials | Participants | Final information fraction | Boundary crossed at trial (year) | Trials after | Participants after |
|---|---|---|---|---|---|---|
| Oral anticoagulants in coronary artery disease (death) | 34 | 23,817 | 2.10 | 16 (1980) | 14 | 16,524 |
| BCG vaccine (tuberculosis) | 13 | 357,347 | 0.24 | not crossed | 0 | 0 |
| Diuretics in pregnancy (pre-eclampsia) | 9 | 6,942 | 0.22 | not crossed | 0 | 0 |
| Topical plus systemic antibiotics (respiratory infection) | 16 | 3,024 | 0.72 | 4 (1991) | 10 | 2,289 |
| Complementary medicine in irritable bowel syndrome (response) | 19 | 1,302 | 0.33 | 19 (2006) | 0 | 0 |
| Intravenous magnesium in myocardial infarction, Egger (death) | 16 | 62,607 | 0.18 | not crossed | 0 | 0 |
| Tiotropium in COPD (exacerbation) | 22 | 23,309 | 3.21 | 5 (2005) | 17 | 19,311 |
| Azithromycin in lower respiratory infection (clinical failure) | 15 | 2,496 | 0.09 | not crossed | 0 | 0 |
| Intravenous streptokinase in myocardial infarction (death) | 33 | 36,974 | 2.92 | 21 (1986) | 7 | 18,036 |
| Acupoint P6 stimulation (nausea) | 16 | 1,826 | 0.58 | 16 (2002) | 0 | 0 |
| Intravenous magnesium in myocardial infarction, Li (death) | 22 | 72,476 | 0.57 | 14 (1995) | 7 | 10,233 |
| Anti-infective central venous catheters (bloodstream infection) | 18 | 4,990 | 0.25 | not crossed | 0 | 0 |

**Table 6.** Exploratory checks of the rediscovery count, added after an AI review and not pre-registered.
Fixed-effect risk ratios are inverse-variance estimates at the trial where the boundary was crossed.
Later trials are counted once each, with shared arms counted once.

| Meta-analysis | Trials analysed | Boundary crossed at (year) | Fixed-effect risk ratio at crossing (95% CI) | Later trials (participants) | Published 1 or 2 years after | Published 3 or more years after |
|---|---|---|---|---|---|---|
| Oral anticoagulants | All, as planned | Sixty Plus Reinfarction (1980) | 0.80 (0.72 to 0.88) | 14 (16,524) | 3 (1,639) | 11 (14,885) |
| Oral anticoagulants | Original comparison: high or moderate intensity, no aspirin (21 of 34 rows) | Drapkin and Merskey (1974) | 0.81 (0.73 to 0.89) | 6 (6,372) | 0 | 6 (6,372) |
| Tiotropium | All, as planned | Niewoehner (2005) | 0.85 (0.78 to 0.93) | 17 (19,311) | 7 (4,259) | 10 (15,052) |
| Tiotropium | Dry-powder inhaler (19 of 22) | Niewoehner (2005) | 0.85 (0.78 to 0.93) | 14 (12,789) | 7 (4,259) | 7 (8,530) |
| Streptokinase | All, as planned | GISSI-1 (1986) | 0.83 (0.77 to 0.89) | 7 (18,036) | 7 (18,036) | 0 |
| Intravenous magnesium (Li) | All, as planned | ISIS-4 (1995) | 1.02 (0.96 to 1.08) | 7 (10,233) | 1 (61) | 6 (10,172) |
| Topical plus systemic antibiotics | All, as planned | Blair (1991) | 0.25 (0.17 to 0.37) | 10 (2,289) | 5 (796) | 5 (1,493) |
| Topical plus systemic antibiotics | Adequate allocation concealment (9 of 16) | Winter (1992) | 0.43 (0.33 to 0.56) | 3 (1,306) | 0 | 3 (1,306) |

## Data and code availability

ClinicalTrials.gov records and OpenAlex works are public and can be downloaded again from their sources; metadat is an open R package.
The code is in `projects/mmx76/P-0005-trials-building-on-trials/code/`, with the order to run it.
Rerunning on a later date gives a slightly different sample, because both sources change.

## Use of AI

This manuscript, the analysis code and the validation ratings were produced by AI agents (Claude, Anthropic) on 2026-12-21, at the request of a person who chose the question and asked for the draft; no person has written or checked any part of it.
One agent wrote and ran the code and the text; a second agent, working only from a rating sheet without citation outcomes, rated the 200 validation pairs.
The sequential boundary code was checked against the standard published boundaries for five equally spaced looks, and the sample-building code was rerun once from the raw downloads to confirm it reproduces the same trial table.
No number has been re-derived independently, and no human review has been done.
An AI review of the first draft, by the same kind of agent, questioned the rediscovery count; a separate agent session then checked each of its points against the metadat data and documentation, added the checks in Table 6, corrected the multi-arm count and revised the text, and its reply to the review is in `notes/`.
The record of the work is the pull request that added this manuscript and its code.
