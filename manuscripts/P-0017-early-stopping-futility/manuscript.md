# Early stopping for futility in brain imaging studies of group differences

*Written by AI (Claude); see Use of AI.*
*Items in square brackets are left for the people who submit it.*

## Abstract

Brain imaging studies often compare two groups, and many of these comparisons end without a difference large enough to matter.
Clinical trials can stop early when this outcome becomes likely, which is called stopping for futility, and the same rules could spare participants and scanning costs in imaging research.
However, it is unclear how often they would work for real brain measures, where differences are small and people are not scanned in random order.
Here, we replayed studies of 128 structural MRI scans drawn from 2,396 people in two public datasets, comparing people with and without autism, men and women, and older and younger adults on ten brain volumes.
A study was futile if the difference in the whole dataset was below 0.5 standard deviations (SD).
Checking e-values after every scan, which limits error rates however often the data are examined, stopped 57.6% of futile studies before the last scan (95% confidence interval 52.1-63.1%), and a single look at 64 scans stopped 60.8%.
E-values stopped more of the autism studies, and the single look more of those comparing men and women, where covariates left less information in each scan.
E-values could also stop early for a clear difference, but had lower power: in simulated studies of a 0.5 SD difference, they detected it by 128 scans in 49%, compared with 73% for the single look.
Scanning one site after another added few wrong conclusions to sequential checks, and real scanning orders gave no sign of harm, although that evidence is weak.
With a smallest difference of interest of 0.3 SD, e-values stopped only 10% of futile studies.
We recommend that imaging studies state the smallest difference of interest and plan at least one look for futility, and that they check after every scan only when they also want to stop early for a difference or continue past the planned size.

**Keywords:** futility; sequential testing; e-values; structural MRI; sample size; study design

## 1 Introduction

Many brain imaging studies compare two groups, such as patients and controls, on a measure of brain structure.
Differences between such groups are often small.
In a consortium analysis of 3,222 people, autism was associated with differences of at most 0.21 standard deviations (SD) in cortical thickness and 0.13 SD in subcortical volume [@vanrooij2018].
Highly cited clinical studies of brain structure had a median of 50 participants [@szucs2020], which is far too few to find differences of this size.
Studies planned for larger differences will therefore often find nothing.

Clinical trials have a remedy for this problem.
A trial can examine its data before the end and stop for futility, meaning that it is unlikely to show a benefit that matters [@lachin2005].
In ten cancer trials analyzed retrospectively, looks for futility could have stopped some of the five trials with no benefit, but also two of the four with moderate benefits [@jitlal2012].
Of seven surgical trials replayed from their own data and dates, two would very likely have stopped for futility [@parsons2022].
Group sequential designs have been recommended for animal experiments for the same reason [@neumann2017].

However, imaging studies rarely use these methods, and there is little evidence on how they would perform.
In positron emission tomography, a sequential analysis with Bayes factors of 40 patients with depression and 40 controls would have stopped after 54 people, in this case because of a clear difference [@svensson2021].
In electroencephalography, planned interim looks reduced the average sample size in simulations based on real data [@veillette2023].
Sequential tests have also shortened functional MRI scans within a person [@carr2021], and an interim look could have ended a study of repeated measurements early [@gerke2017].
To our knowledge, no study has replayed completed MRI comparisons between groups to measure how often futile ones could be stopped.

Recent statistical methods make early stopping simpler.
An e-value measures the evidence against a hypothesis, and it can be examined after every participant without inflating the error rate [@grunwald2024].
Studies can therefore stop at any time, or continue beyond the planned sample size.
Most work on e-values concerns stopping when there is an effect.
Their use for futility has been studied mainly in theory and simulation [@sokolova2026; @baas2026], and an analysis of more than 20,000 clinical trials with e-values did not consider it [@long2026].
Two questions remain for imaging.
First, real differences between groups are rarely exactly zero, and a small real difference can keep a study running without an answer.
Second, sequential methods assume that people are exchangeable over time, whereas scanners drift, sites start at different times and patients may be scanned before controls.

Here, we replayed studies of 128 people drawn from two large MRI datasets.
We compared e-values after every scan with an established sequential test and with one interim look halfway.
We then tested the two sequential methods in people ordered by their real scan dates, and in studies that completed one site before the next.
We found that each method stopped about 60% of futile studies, but that they differed in which studies they stopped and in how many real differences they missed.

## 2 Methods

### 2.1 Data and ethics

We used two large public datasets and six smaller ones (Supplementary Table S1).
The Precision Aging Network scanned adults aged 49-79 at four sites in the United States over more than four years [@barnes2025; @pandata].
We included n=1,123 people (347 men, 776 women) and made two comparisons, 65 and over against under 65 and men against women.
The Autism Brain Imaging Data Exchange (ABIDE I and II) combines studies of autism from many sites [@dimartino2014; @dimartino2017].
We included n=1,273 people aged 6-30 from 24 sites (561 with autism, 712 with typical development), selected as in our study of harmonization [@harmonization].
The smaller studies came from OpenNeuro, were chosen because their scan times had been kept, and included 46 to 122 people each.
They compared depression [@baranger2021; @liuzzi2022], schizotypy [@iseli2025], synesthesia [@racey2023], reading or spelling difficulty [@banfidata] and first-episode psychosis [@lopezcaballero2024] with controls.

This study analyzed only de-identified data that are already public.
The source studies obtained consent and ethical approval, as described in their own publications.
[Ethics statement for the submitting institution.]

### 2.2 Brain measures

We studied ten volumes, each summed over the left and right sides: hippocampus, amygdala, thalamus, caudate, putamen, pallidum, accumbens, lateral ventricle (on a log scale), cerebral cortex and cerebral white matter.
For the OpenNeuro datasets, including the Precision Aging Network, we measured them on T1-weighted scans with SynthSeg in its robust mode [@billot2023], as distributed with FreeSurfer 7.4.1.
ABIDE volumes were published FreeSurfer results [@fischl2012], and the two kinds of measure were never mixed in one comparison.
We excluded SynthSeg results with any quality score below 0.65, people with a value more than 5 scaled median absolute deviations from their site's median, and studies left with fewer than 15 people in a group.
The quality limit removed the most scans from two small studies, of schizotypy (51 of 137) and depression in adults (19 of 87), and from a seventh study, of autism [@fadeev2024], which was then dropped because only 25 of its 74 scans passed.

Each measure was treated as the single outcome of its own study.
The group difference came from a linear model with age, sex, head size and site, leaving out age or sex when it defined the groups.
Differences are in SD of the residuals.

### 2.3 Stopping rules

A study was planned for 128 people, the usual number for detecting a difference of 0.5 SD with 80% power in a two-sided test at $\alpha = 0.05$.
We took 0.5 SD as the smallest difference of interest [@lakens2018].
A study could stop for a difference, stop for futility, or end without either answer, which we call inconclusive.

**E-values after every scan.**
After $n$ people, the linear model gives a t statistic $t_n$ for the group difference with $\nu_n$ residual degrees of freedom.
Let $g_n$ be the variance of the estimated difference relative to the residual variance, which is $4/n$ for equal groups and no covariates.
The evidence for a difference is

$$
E_n = \left(1+\frac{\tau^2}{g_n}\right)^{-1/2} \left(\frac{1+t_n^2/\nu_n}{1+t_n^2/\{\nu_n(1+\tau^2/g_n)\}}\right)^{(\nu_n+1)/2},
$$

which compares differences centered at zero with an SD of $\tau = 0.5$ against no difference [@lindon2026].
The evidence for futility is measured in each direction by

$$
F_n^{\pm} = \frac{f(t_n;\, \nu_n,\, 0)}{f(t_n;\, \nu_n,\, \pm 0.5/\sqrt{g_n})},
$$

where $f(t; \nu, \lambda)$ is the density of a noncentral t distribution with $\nu$ degrees of freedom and noncentrality $\lambda$.
It increases when the data fit no difference better than a difference of 0.5 SD in that direction.
The study stops for a difference when $E_n$ reaches 20, and for futility once both $F_n^{+}$ and $F_n^{-}$ have reached 5.
If the linear model holds, with normal errors, equal spread in the two groups and a constant difference, a study with no difference ever reaches the first limit with probability at most 5%, however often the data are examined [@perezortiz2024].
Likewise, a study with a difference of 0.5 SD ever reaches the second with probability at most 20%, and larger differences make this less likely.
These limits bound the two kinds of wrong stop.
They do not ensure 80% power to declare a difference, because a study can also end inconclusive.

**Sequential t test.**
Wald's sequential probability ratio test in its t test form also checks after every scan [@wald1945; @schnuerch2020].
It uses one likelihood ratio, for a difference of exactly 0.5 SD in either direction against none, and stops for a difference at 16 and for futility at 0.21.
Its limits are approximate.

**One interim look.**
The simplest rule tests the difference once, at 64 of the 128 people, and stops for futility if p > 0.33.
If the trend seen so far continued, the full study would then have less than about a 20% chance of p < 0.05.
Otherwise the study is completed and tested at $\alpha = 0.05$, and it is inconclusive if p ≥ 0.05.

### 2.4 Replayed studies

**Futile studies.**
For each of the three large comparisons, we drew 1,000 studies of 64 people per group in random order.
Studies of autism came from as few randomly chosen sites as gave 64 people per group.
With ten measures, this gave 30 comparisons.
A comparison was futile if the estimated difference in the whole dataset was below 0.5 SD in either direction.
The main outcome was the percentage of futile studies stopped for futility before scan 128, averaged over the futile comparisons with equal weight.

**Scanning order.**
We compared each order with random orders of the same people, for the two methods that check after every scan.
These studies ran to their full size, and the results were judged against the full study.
In real order, we used the six small studies and nine studies of 124 or 125 people dealt in turn from the Precision Aging Network, each used for age and for sex, for 24 comparisons and 1,000 random orders of each.
Site by site, every site was completed before the next began, with the sites in random order.
For each large comparison, we drew 300 such studies and 20 random orders of each, from 100 people at each of the four Precision Aging Network sites or from everyone at 6 random ABIDE sites.
A conclusion was wrong if the full study contradicted it: a stop for a difference where the full study had p ≥ 0.05, or a stop for futility where it estimated a difference of 0.5 SD or more.
The outcome was the increase in wrong conclusions per 100 studies.

### 2.5 Statistical analysis

We tested two hypotheses about the e-values.
The first was that they stop more than 50% of futile studies, and the second was that neither order adds 5 or more wrong conclusions per 100 studies.
A hypothesis was supported if the whole 95% confidence interval (CI) lay on the predicted side of its limit, for both orders in the second.
CIs are the estimate plus and minus 1.96 SDs.
The SD was taken over 500 bootstrap samples of people, and of sites for ABIDE, with the futile comparisons identified again in each sample.
For the real order it was taken over the random orders, so that interval does not reflect which people or studies were included.

The study was pre-registered before any brain measure was examined.
A dated amendment, also made before then, kept the Precision Aging Network after we learned that its dates had been shifted by 1 to 15 days for each person.
In a replayed study this moved people by 0.2 places on average, and we also report results without this dataset.
We had previously compared autism with typical development on similar measures in the same ABIDE data [@harmonization], so that comparison was not a blind prediction.
The other results were planned as estimates without a test, except for two exploratory analyses added after the results were known.
One asked how many independent people without covariates would carry the same information as 128 people in each comparison, which is the average of $4/g_n$.
The other compared the results for single measures with the simulations below.

Before the data were examined, we simulated 4,000 studies for each of several true differences, with normal measures, equal groups and one covariate unrelated to the groups.
We also simulated studies that break the assumptions of the methods.
Costs assume one hour of scanning per person at $500 to $650, the range of public rates at three US universities in December 2026 [@ratewayne; @rateutah; @ratekentucky].

## 3 Results

### 3.1 In simulations, sequential tests stop more studies when there is no difference

With no true difference, e-values stopped 81% of simulated studies for futility by 128 scans, the sequential t test 86% and the single look 67% (Figure 1a).
These percentages fell quickly as the true difference grew, to 43%, 48% and 39% at 0.3 SD.
At a true difference of 0.5 SD, all three stopped 15% to 17% of studies for futility.

The sequential rules declared fewer differences by 128 scans (Figure 1b).
At 0.5 SD, e-values declared a difference in 49% of studies, the sequential t test in 65% and the single look in 73%.
On average, they also used fewer scans at every size of difference (Figure 1c).

![**Figure 1. Performance of three stopping rules in simulated studies.** (a) Percentage of studies stopped for futility, (b) percentage that declared a difference and (c) average number of scans used, by the true difference in standard deviations (SD). Studies were planned for 128 scans, with equal groups, normal measures and a covariate unrelated to the groups. E-values and the sequential t test check after every scan, and the single interim look is at 64 scans. The dotted line is the smallest difference of interest, 0.5 SD. Each point is 4,000 studies.](figures/fig1-simulated.png)

### 3.2 More than half of futile studies were stopped early

Of the 30 comparisons, 20 were futile: all ten measures for autism, nine for sex and one for age.
E-values stopped 57.6% of futile studies before the last scan (CI 52.1-63.1%), which supported our first hypothesis (Figure 2a).
The sequential t test stopped 63.2% (CI 57.1-69.4%) and the single look 60.8% (CI 56.1-65.5%).

The comparisons differed.
For autism, e-values stopped 74.2% of studies (CI 68.3-80.2%) and the single look 64.0% (CI 59.8-68.2%).
For sex, this was reversed, at 43.7% (CI 37.9-49.5%), below the 50% limit, and 62.0% (CI 58.0-66.0%).
The one futile measure for age, the hippocampus, had a difference of 0.49 SD, and all three rules stopped fewer than 20% of its studies.
Repeated without the Precision Aging Network, with new random draws, the analysis rests on autism alone and supported the hypothesis, at 74.7% (CI 68.6-80.8%).

E-values stopped 0.4% of futile studies by 32 scans, 20% by 64 and 43% by 96 (Figure 2b).
The median stop was at 76 scans.
By 200 scans, they had stopped 88% of the futile studies of autism, 65% of those of sex and 16% of the one for age.

![**Figure 2. Futile studies stopped early.** (a) Percentage of futile studies stopped for futility before 128 scans, for all 20 futile comparisons and for each pair of groups, with the number of futile measures in brackets. Bars are 95% confidence intervals, and the dotted line is the 50% limit of the first hypothesis. (b) Percentage stopped by the number of scans done, including scan 128, averaged over the 20 futile comparisons. A study was futile if the difference in the whole dataset was below 0.5 SD.](figures/fig2-futile-studies-stopped.png)

### 3.3 Early stopping depends on the information in each scan

For autism and age, the percentage of studies stopped by e-values was within 10 percentage points of the simulated value for a difference of the same size (Figure 3a, exploratory).
For sex, it was lower by about 20 to 30 points for the seven measures with differences below 0.2 SD.
After adjusting for covariates, 128 people carried as much information as 120 people without covariates for autism and 121 for age, but only 70 for sex.

The single look responded differently (Figure 3b).
It stopped a similar share of studies of very small differences for autism and for sex, but it also stopped more studies of larger differences for sex than the simulations predicted.
The cortex differed by 0.75 SD between men and women, and the single look stopped 15.5% of these studies for futility, compared with 4.1% for e-values.
This was the only measure for sex with a difference above 0.5 SD.

![**Figure 3. Studies stopped for futility, by the size of the difference.** Each point is one of ten brain measures in one comparison, from 1,000 studies of up to 128 scans, for (a) e-values after every scan and (b) one interim look at 64 scans. Shading marks futile comparisons, with a difference below 0.5 SD in the whole dataset. The line is the result in simulated studies, as in Figure 1a.](figures/fig3-by-measure.png)

### 3.4 Savings come with missed differences

In futile studies, e-values saved an average of 31 of the 128 scans and the single look saved 39 (Table 1), or about $15,000 to $25,000 of scanning per study.
The advantage of the single look came from the comparison of sex, where futile studies used 88 scans with it and 111 with e-values.
For autism they used 87 and 85, and for age 116 and 97 (Supplementary Table S5).
Where the difference was 0.5 SD or more, both sequential rules also stopped early for a difference and saved 55 to 61 scans, whereas the single look saved 3.

The price was missed differences.
Of studies with a difference of 0.5 SD or more, e-values declared it in 82% by 128 scans, the sequential t test in 89% and the single look in 92%.
Most of the other studies with e-values were inconclusive and could have continued.
At 200 scans, e-values had declared a difference in 92%.
Most of these differences were well above 0.5 SD, so the loss was smaller than at exactly 0.5 SD in the simulations (49% for e-values and 73% for the single look).
For the five real differences below 0.5 SD (p < 0.05 in the whole dataset), e-values stopped for futility in 41% of studies and the single look in 48%.

Errors were within their limits.
E-values stopped 3.9% of studies with a difference of 0.5 SD or more for futility (limit 20%), and at most 11.8% for any one measure.
With group labels shuffled, they declared a difference in 1.5% of studies (limit 5%), compared with about 4% for the sequential t test and the single look.
Studies that stopped early for a difference overestimated it.
For age, the average estimate at stopping was 0.81 to 1.19 SD across measures, where the whole dataset gave 0.49 to 0.99 SD.
For the amygdala in men and women, it was 0.98 SD instead of 0.27 SD, in the 5% of studies that declared a difference.

**Table 1. Scans used and conclusions of three stopping rules in real data.** Averages over 20 futile comparisons and 10 comparisons with a difference of 0.5 SD or more in the whole dataset, in studies of at most 128 scans. Stops for futility in futile studies are those before scan 128, and the other rows include scan 128. Savings are for futile studies, at $500 to $650 per scan.

| | E-values | Sequential t test | One interim look |
|---|---|---|---|
| **Futile studies** | | | |
| Stopped for futility | 58% | 63% | 61% |
| Average scans used | 97 | 97 | 89 |
| Savings per study | $15,000-20,000 | $16,000-20,000 | $19,000-25,000 |
| **Difference of 0.5 SD or more** | | | |
| Difference declared | 82% | 89% | 92% |
| Stopped for futility | 4% | 3% | 5% |
| Inconclusive at 128 scans | 14% | 8% | 3% |
| Average scans used | 73 | 67 | 125 |

### 3.5 Scanning order adds few wrong conclusions

With e-values, the real order changed the number of wrong conclusions by -0.4 per 100 studies (CI -1.6 to 0.9) compared with random orders, and completing one site after another changed it by 0.2 (CI -0.9 to 1.4; Figure 4).
Both intervals lay below 5, which supported our second hypothesis.
The verdict was the same for the sequential t test, without the Precision Aging Network, and, for the real order, with the scan date in the model (Supplementary Table S3).
We did not test the single look in this way.

The test of the real order was weak, because wrong conclusions were rare in any order.
E-values gave only 1 in 240 real-order replays (permutation p = 0.82 for more in the real order).

![**Figure 4. Extra wrong conclusions when people are not scanned in random order.** Difference from random orders of the same people, for studies replayed in their real scanning order and for studies that completed one site before the next. A conclusion is wrong if the full study contradicts it. Bars are 95% confidence intervals, and the dotted line is the limit of 5 per 100 studies.](figures/fig4-order.png)

### 3.6 The smallest difference of interest determines what can be stopped

With a smallest difference of interest of 0.8 SD, e-values stopped 77% of futile studies, and with 0.3 SD they stopped 10% (Supplementary Table S3).
A stricter limit of 10 in place of 5 for futility stopped 38%.

Studies of the whole cortex could not stop early.
With 68 cortical regions tested separately in 100 studies each of age and sex, no study had an answer in every region by 128 scans.
Stopping at the first answer would have left most real differences unanswered.
The first answer came after 32 scans on average for age and 53 for sex, when almost all of the regions that differed by 0.5 SD or more (12 and 5) still had no answer.

## 4 Discussion

We replayed MRI studies of group differences and found that about 60% of futile ones could be stopped before their last scan.
Checking e-values after every scan and looking once at the halfway point stopped a similar number overall, but not in the same comparisons.
Scanning order added few wrong conclusions to the sequential checks, although the evidence from real orders is limited.

The choice between the two depends on what else the study needs.
One planned look requires only a standard test, and it stopped as many futile studies as checking after every scan.
It also kept more power, because any rule that can stop early for a difference gives up some power at a fixed maximum.
In simulated studies of the planned difference of 0.5 SD, 128 scans were enough to declare it in 73% of studies with the single look and only 49% with e-values.
However, the single look forecasts the final p-value and does not show that the difference is small.
When covariates remove much of the information, as head size probably does in comparisons of men and women, it may therefore stop more studies of real differences, as it did for the cortex.
E-values stop for futility only once the data count against a difference that matters, so less information should mean later stopping instead of more errors.
They can also stop early for a clear difference, and a study can continue past its planned size.

The sequential t test performed at least as well as e-values on every row of Table 1.
It has been recommended for psychology for this reason [@schnuerch2020].
It declared a difference more often when group labels were shuffled, although still within the 5% limit.
E-values instead offer error limits that are guaranteed when the model holds, and evidence for a difference that does not depend on naming one size.
Either is a reasonable choice for checking after every scan.

Our results agree with earlier work.
Looks for futility stopped some clinical trials with no benefit but not all, and carried a risk of stopping trials with moderate benefits [@jitlal2012; @parsons2022].
Simulations of sequential Bayes factors in positron emission tomography stopped about 60% of studies with no difference by 30 people per group [@svensson2021], using a broader alternative and a slightly lower limit than ours.
What we add is evidence from real brain measures, where differences are seldom zero and covariates and sites reduce the information in each scan.

Futility is always relative to the smallest difference of interest.
All ten measures were futile for autism at 0.5 SD, but a difference of 0.2 SD can be real and important for understanding a condition.
Our results do not suggest that such differences should be ignored.
They show that a study of 128 people planned for 0.5 SD will rarely find them, and that it can often learn this before all its scans are done.
A study of 0.3 SD needs about 350 people with a standard test, and its futility should be judged against a plan of that size.

We suggest the following for imaging studies that compare groups.

- **State the smallest difference of interest and one primary measure before scanning.** Early stopping cannot be planned without them, and a map of the whole brain takes far longer to settle than a single measure.
- **Plan at least one look for futility.** A single look halfway is simple and keeps the most power, and we suggest it when stopping futile studies is the only aim and the covariates are nearly balanced between groups.
- **Check after every scan,** with e-values or the sequential t test, if the study also wants to stop for a clear difference, or may continue past its planned size. Expect few stops early on: with e-values, 8% of futile studies had stopped by 50 scans when the smallest difference of interest was 0.5 SD. Plan for more scans than a standard study, to make up for the lower power.
- **Calculate how much information the covariates leave.** This needs only the expected group, age, sex, head size and site of each participant, and a comparison with half the information needs about twice the scans.
- **Scan both groups throughout the study.** In simulations where the scanner drifted and patients were mostly scanned first, the e-values for futility crossed their limit at some point in 88% of studies with a difference of 0.5 SD (limit 20%), against 17% when the groups arrived evenly (Supplementary Table S4).

There are several limitations.
First, the percentage of futile studies stopped is an average over three pairs of groups, in which autism contributes half of the futile comparisons, and another mix would give another average.
Second, we classified comparisons by their estimated differences, and one of them, at 0.49 SD, was close to the limit.
Third, real scanning order was available for only 15 sets of people, nine of them from one study, and the order of sites was simulated in both large datasets.
Random orders also cannot reveal a drift that is already present in the scans of one group.
Fourth, the single look was not tested for scanning order, and only one measure for sex had a difference above 0.5 SD, so its behavior there needs confirmation.
Fifth, the error rates of sequential tests depend on equal spread in the two groups.
Here the ratio of their SDs was between 0.93 and 1.33.
In simulations with one group a quarter the size of the other and twice its spread, e-values exceeded both of their limits (Supplementary Table S4).
Sixth, we studied volumes from structural MRI in cross-sectional comparisons, and functional MRI, change over time and treatment effects may behave differently.

Altogether, imaging studies can plan to stop when they are unlikely to find a difference that matters.
One look halfway captures much of the benefit, and checking after every scan adds the option to stop for a difference, or to continue, at the cost of some power.

## Data and Code Availability

The Precision Aging Network (ds007522) and the smaller studies (ds003653, ds007694, ds004466, ds005234, ds003568, ds002862 and ds004837) are openly available from OpenNeuro under CC0.
ABIDE I and II are openly available from the fcp-indi bucket under CC BY-NC-SA, and figures and tables with ABIDE results carry that license.
The [pre-registration](https://github.com/sci-commons/public-test/blob/main/projects/mmx76/P-0017-stop-imaging-early/PREREGISTRATION.md) (P-0017), its [amendment](https://github.com/sci-commons/public-test/blob/main/projects/mmx76/P-0017-stop-imaging-early/AMENDMENT-2026-12-23.md), all code and summary tables are in the folder projects/mmx76/P-0017-stop-imaging-early at https://github.com/sci-commons/public-test.
The pre-registration calls futile studies doomed, and the halfway check is the single interim look here.
No data from individual people are shared.

## Use of AI

An AI system (Claude) wrote the plan, code, analyses, figures and this text at the direction of a person.
That person chose the question, e-values with a check after every scan as the main method, and the two comparison methods, and decided to keep the Precision Aging Network after its shifted dates were found.
A second AI agent recomputed the main results from the plan alone, with separate code and random draws, and reached the same verdicts (Supplementary Section S1).
For this article, the main analyses were rerun from the source files and matched the published tables exactly.
No person has yet checked the numbers.
[To be updated by the authors before submission, here and in the cover letter.]

## Author Contributions

[To be completed before submission.]

## Declaration of Competing Interests

[To be completed before submission.]

## Funding

[To be completed before submission.]

## Acknowledgements

We acknowledge the members of the Precision Aging® Network for their contribution to the research: B. Aimagamabetova, A. Aldabergenova, C. Anderson, M. Albert, C. Babbitt, C. A. Barnes, S. Beres, N. Bhadra, A. Bilgin, Y.F. Bolla, A. Bonfitto, A. Box, R. D. Brinton, E. Burrows, D. Cabral, V. D. Calhoun, S. Callahan, C. Camargo, C. Carrasco, D. Chambers, NK. Chen, Z. Chen, D. Coon, M. M. Crespo, M.D. De Both, W. Degnan III, M. Dehghan Rouzi, K. A. Delgado, A. Dolby, J. Don, V. M. Dotson, K. P. Doyle, K. Ellingson, M. Fan, A. Feal Rodriguez, S. Fox-Rosellini, J.B. Frye, L. F. Gladulich, A. Glinka, L. Gossa, S. Han, M. Hay, S. Hoscheidt, M.J. Huentelman, T. James, K. Johnson, M. Johnson, D. Kartchner, S.-Y. Kim, B.J. LaFleur, J.J. Lah, A.J.B. Lee, M. Lee, G. Leito, A.I. Levey, B. Levin, S. Matijevic, M.R. Mehl, N. Merchant, S. Merritt, D. Metz, C.S. Mitchell, M. Modjeski, A. Moghekar, C. H. Na, B. Najafi, M. Naymik, K. Norton, T. Nuno, B. Nursal, E. Paitel, P. Pattany, J. Pekar, C.A. Pettigrew, G. Pfaff, V. Pfeifer, S.-E. Roh, T. Rundek, J. R. Runyon, L. Ryan, D. Sama-Borbon, K. Sanders, N. Schork, S. Scott, S. Sharma, A. Sidhu, J. Simon, J. Sloan, T. Smith, S. Sockanathan, A. Sokan, A. Soldan, S. Soto, B. Stark, E. M. Sternberg, X. Sun, M. Swartzlander, F. Taguinod, R. Tandon, M. Taylor John, T. Trouard, C. Ugonna, J.G. Varelo Saboria, H. Venkatachalam, L. White, P. F. Worley, J. Xie, Y. Yang, C. Ye, T. Yuhas, T.K. Zepeda, J. Zhou.
Data collection and sharing for the Precision Aging Network (PAN) is funded by the National Institute on Aging (National Institutes of Health Grant "Closing the Gap Between Cognitive Health Span and Human Lifespan" (U19AG065169)).
The grantee organization is the University of Arizona.
[Other acknowledgements.]

## Supplementary Material

### S1. Checks of the numbers

A second AI agent wrote separate code from the plan and its amendment.
It found the same people, the same 20 futile comparisons and the same wrong conclusions in the real orders.
Its own random draws gave 58.2% of futile studies stopped by e-values (CI 52.5-63.9%), 64.0% by the sequential t test and 61.6% by the single look.
Extra wrong conclusions were -0.3 per 100 studies in real order (CI -1.6 to 0.9) and 0.2 site by site (CI -1.0 to 1.3).
On the same 2,000 drawn studies of autism, the conclusions of the two programs agreed in more than 99.9% of cases.

Scans were measured on cloud computers with three types of processor.
One of ten repeated scans differed by 0.14%, above the limit of 0.1% that we had set for this check.
We therefore extended the check to 30 scans on two types, and repeated 15 from the third type and 37 that had been processed in batches.
No measure differed by more than 0.004 SD.
A model with the processor type gave similar results, in which e-values stopped 57.1% of futile studies (CI 51.6-62.7%), and both hypotheses were still supported.

### S2. Supplementary tables

**Table S1. People in each comparison, after exclusions.** Values are numbers of people and mean age in years with its standard deviation. The six smaller studies were used only for the real scanning order.

| Dataset | Group | People | Men | Age |
|---|---|---|---|---|
| Precision Aging Network | 65 and over | 570 | 197 | 70.7 (4.0) |
| Precision Aging Network | Under 65 | 553 | 150 | 57.6 (4.3) |
| Precision Aging Network | Men | 347 | 347 | 65.2 (7.6) |
| Precision Aging Network | Women | 776 | 0 | 63.8 (7.8) |
| ABIDE I and II | Autism | 561 | 471 | 13.9 (4.9) |
| ABIDE I and II | Typical development | 712 | 521 | 13.9 (5.1) |
| ds003653 | Depression | 28 | 7 | 30.0 (7.0) |
| ds003653 | Healthy | 38 | 10 | 28.3 (6.1) |
| ds007694 | High schizotypy | 41 | 10 | 21.8 (2.1) |
| ds007694 | Low schizotypy | 44 | 15 | 22.3 (1.8) |
| ds004466 | Synesthesia | 98 | 22 | 36.2 (13.2) |
| ds004466 | Controls | 24 | 6 | 36.2 (13.8) |
| ds003568 | Depression, adolescents | 26 | 7 | 16.5 (1.6) |
| ds003568 | Healthy adolescents | 20 | 9 | 15.1 (1.8) |
| ds002862 | Reading or spelling difficulty | 34 | 20 | 9.0 (0.5) |
| ds002862 | Typical readers | 20 | 12 | 9.2 (0.9) |
| ds004837 | First-episode psychosis | 34 | 25 | 22.7 (3.8) |
| ds004837 | Healthy | 25 | 14 | 24.6 (5.1) |

**Table S2. Results for each measure.** The difference is in the whole dataset, in standard deviations (SD), and is positive when volumes are larger in people with autism, men, or people aged 65 and over. Percentages are of 1,000 studies of up to 128 scans. Comparisons below 0.5 SD are futile. The lateral ventricle is on a log scale.

| Comparison | Measure | Difference (SD) | Stopped for futility: e-values | Stopped for futility: sequential t test | Stopped for futility: one look | Difference declared: e-values |
|---|---|---|---|---|---|---|
| Autism | Hippocampus | 0.04 | 78.7% | 85.0% | 67.0% | 2.0% |
| Autism | Amygdala | 0.10 | 65.7% | 73.5% | 60.1% | 4.9% |
| Autism | Thalamus | 0.00 | 73.1% | 80.1% | 63.9% | 1.7% |
| Autism | Caudate | 0.06 | 82.1% | 88.9% | 71.9% | 0.7% |
| Autism | Putamen | 0.02 | 80.3% | 87.9% | 66.0% | 1.5% |
| Autism | Pallidum | 0.04 | 82.9% | 89.3% | 69.8% | 1.4% |
| Autism | Accumbens | -0.03 | 73.4% | 80.2% | 61.5% | 1.9% |
| Autism | Lateral ventricle | 0.20 | 63.2% | 70.9% | 56.2% | 3.4% |
| Autism | Cerebral cortex | -0.03 | 74.2% | 79.9% | 63.7% | 1.7% |
| Autism | Cerebral white matter | -0.14 | 68.6% | 75.2% | 59.8% | 3.6% |
| Sex | Hippocampus | -0.03 | 50.4% | 57.9% | 67.7% | 0.3% |
| Sex | Amygdala | 0.27 | 31.6% | 34.7% | 56.3% | 5.0% |
| Sex | Thalamus | -0.13 | 51.2% | 58.0% | 67.0% | 0.6% |
| Sex | Caudate | -0.16 | 45.3% | 48.7% | 61.2% | 1.2% |
| Sex | Putamen | 0.11 | 44.8% | 49.8% | 62.5% | 1.9% |
| Sex | Pallidum | 0.04 | 49.7% | 54.6% | 67.6% | 0.6% |
| Sex | Accumbens | 0.05 | 50.0% | 57.8% | 68.0% | 1.1% |
| Sex | Lateral ventricle | 0.10 | 44.3% | 49.8% | 58.6% | 2.0% |
| Sex | Cerebral cortex | -0.75 | 4.1% | 2.7% | 15.5% | 48.1% |
| Sex | Cerebral white matter | -0.39 | 25.9% | 26.2% | 49.0% | 5.7% |
| Age | Hippocampus | -0.49 | 16.1% | 16.4% | 18.3% | 42.0% |
| Age | Amygdala | -0.63 | 5.5% | 4.2% | 8.0% | 73.5% |
| Age | Thalamus | -0.99 | 0.8% | 0.0% | 0.1% | 98.7% |
| Age | Caudate | -0.53 | 10.8% | 11.1% | 14.0% | 54.3% |
| Age | Putamen | -0.55 | 11.8% | 10.5% | 12.4% | 59.3% |
| Age | Pallidum | -0.91 | 0.9% | 0.3% | 0.7% | 97.5% |
| Age | Accumbens | -0.78 | 1.9% | 0.8% | 2.0% | 93.8% |
| Age | Lateral ventricle | 0.90 | 0.7% | 0.1% | 0.5% | 97.9% |
| Age | Cerebral cortex | -0.93 | 0.8% | 0.1% | 0.2% | 98.1% |
| Age | Cerebral white matter | -0.84 | 1.5% | 0.4% | 1.0% | 95.2% |

**Table S3. Results under other settings.** Percentage of futile studies stopped for futility before 128 scans and extra wrong conclusions per 100 studies, with 95% confidence intervals where they were computed. E-values unless stated. The comparison of left- and right-handed people used the Precision Aging Network.

| Setting | Futile studies stopped | Extra wrong conclusions, real order | Extra wrong conclusions, site by site |
|---|---|---|---|
| Main analysis | 57.6% (52.1 to 63.1) | -0.4 (-1.6 to 0.9) | 0.2 (-0.9 to 1.4) |
| Sequential t test | 63.2% (57.1 to 69.4) | -0.5 (-1.4 to 0.4) | 0.1 (-1.3 to 1.6) |
| Sequential t test, without the Precision Aging Network | 81.4% (75.6 to 87.2) | -0.4 (-2.0 to 1.2) | 1.6 (-1.3 to 4.5) |
| Without the Precision Aging Network | 74.7% (68.6 to 80.8) | -0.4 (-2.1 to 1.3) | 1.2 (-0.6 to 2.9) |
| Scan date in the model |  | -0.3 (-1.6 to 1.0) |  |
| Processor type in the model | 57.1% (51.6 to 62.7) | 0.1 (-1.1 to 1.3) | 0.1 (-1.0 to 1.3) |
| Smallest difference of interest 0.3 SD (18 futile comparisons) | 9.8% |  |  |
| Smallest difference of interest 0.8 SD (25 futile comparisons) | 76.9% |  |  |
| Limit of 10 in place of 5 for futility | 37.8% |  |  |
| Left- against right-handed people (10 futile comparisons) | 77.5% |  |  |

**Table S4. Error rates in simulated studies that break the assumptions.** Percentage of 3,000 simulated studies, checked after each of 400 scans, in which the evidence ever crossed a limit in the wrong direction. A crossing for futility counts even if the study had already stopped for a difference, so these are upper bounds on wrong stops. The limits are 5% and 20%. In the unequal case, one person in five was in the group with twice the spread.

| Simulated studies | Evidence for a difference when there is none | Evidence for futility when the difference is 0.5 SD |
|---|---|---|
| Assumptions hold | 3.2% | 17.8% |
| Skewed measures | 2.0% | 16.5% |
| Unequal groups with unequal spread | 21.9% | 37.9% |
| Scanner drift, groups arrive evenly | 3.5% | 16.8% |
| Scanner drift, patients mostly first | 72.3% | 87.5% |

**Table S5. Average scans used in each comparison.** Studies of at most 128 scans, averaged over the measures with the same kind of difference.

| Comparison | Difference in the whole dataset | Measures | E-values | Sequential t test | One interim look |
|---|---|---|---|---|---|
| Autism | Below 0.5 SD | 10 | 85 | 82 | 87 |
| Sex | Below 0.5 SD | 9 | 111 | 115 | 88 |
| Age | Below 0.5 SD | 1 | 97 | 88 | 116 |
| Sex | 0.5 SD or more | 1 | 106 | 101 | 118 |
| Age | 0.5 SD or more | 9 | 69 | 64 | 125 |

## References
