# Correcting for multiple comparisons across regions in individual brain chart assessments

*Written by AI (Claude); see Use of AI.*
*Items in square brackets are left for the people who submit it.*

*Pre-registration: [P-0012](https://github.com/sci-commons/public-test/blob/main/projects/mmx76/P-0012-panel-false-alarms/PREREGISTRATION.md), with [amendments](https://github.com/sci-commons/public-test/tree/main/projects/mmx76/P-0012-panel-false-alarms). (Temporary note, to move into its own section before submission.)*

## Abstract

Brain charts compare each region of a person's scan with the range expected for their age and sex, which promises assessments of single patients.
However, a scan gives hundreds of measures, and each has a range that 5% of healthy people fall outside by design.
Most healthy people therefore have at least one measure that looks abnormal.
Here, we reviewed how studies handle this within a person, and measured how well four corrections for multiple comparisons work when a chart is calibrated to a new site.
Of 53 studies that flagged single regions in single people, 48 used no correction across regions.
In healthy people with 204 cortical measures, 97% had at least one false positive without a correction, even after the chart was calibrated to 39 local controls.
Each of the four corrections brought this to 5% or less.
The cost is sensitivity: a single measure moved by 3 standard deviations was found 83% of the time without a correction and 21% to 24% of the time with one.
Of these four, a cutoff that allows for the correlation between regions lost the least, although the differences were small.
When many regions were abnormal, controlling the false discovery rate found more of them, but one person in five then had a false positive.
A panel of 19 blood tests gave the same picture at a smaller cost, with a false positive in 47% of healthy people without a correction, where we had predicted more than half.
We recommend calibrating the chart, using one corrected cutoff for everyone when a person's scan is read region by region, and choosing one or a few regions beforehand when the expected change is subtle.

**Keywords:** brain charts; normative modeling; multiple comparisons; false positive rate; individual-level inference; reference intervals

## 1 Introduction

Brain charts give the range of a brain measure expected for a person's age and sex, much as growth charts do for height [@bethlehem2022].
Scientists use them to find the regions where a single person falls outside the range, often called extreme deviations, and so to describe disorders whose effects differ from patient to patient [@marquand2016; @segal2023].

However, a person has many regions.
A 95% range leaves out 5% of healthy people by design, so a scan with 200 measures gives about 10 false positives in a healthy person.
Previous work has reported this directly.
In a study of 1,237 healthy individuals, 72% had at least one unusually thin region and 79% at least one with an unusually large surface area [@haas2024].
Two studies noted that the chance of an extreme deviation accumulates across regions [@lv2021; @bayer2025].

Other fields that assess one person on many measures have met this problem.
In neuropsychology, one or more low scores on a long test battery are common in healthy adults [@binder2009], the share of healthy people with one or more can be computed from the correlations between tests [@crawford2007], and corrections have been compared for a single person's scores [@huizenga2016; @zadelaar2017].
In laboratory medicine, joint ranges that hold a whole panel of tests at once have been derived [@liu2024].

Brain charts add a difficulty.
The chart comes from other sites, and has to be calibrated to a new one with a small number of local controls [@chen2026; @calibratecharts].
A correction for many regions relies on the far tails of the chart, where errors matter most.
In voxel-based morphometry, for example, comparing one healthy person with 16 controls gave at least one significant increase in up to 93.5% of cases, even at a corrected threshold [@scarpazza2013].
Some studies have also preferred a fixed cutoff to controlling the false discovery rate (FDR), because the FDR sets a different cutoff for each person and makes people harder to compare [@wolfers2020; @segal2023; @ma2024], or because a fixed cutoff is more sensitive [@holz2023].
To our knowledge, no study has measured how often healthy people have false positives under different corrections on a brain chart, or what each correction costs in sensitivity.

Here, we reviewed how brain chart studies flag regions within a person, and then compared four corrections in healthy people from sites that the chart had not seen.
We found that most studies use no correction within a person, and that after calibration every correction we tested kept false positives near their target.
The corrections differed little when one region was abnormal, and more when many were.
We repeated the comparison on a panel of blood tests, where the same problem arises and the tests are nearly unrelated.

## 2 Methods

### 2.1 Review of current practice

We searched PubMed on January 2, 2027, for studies of normative models or brain charts (search terms in Supplementary Section S1), which gave 248 records.
We kept original studies that scored at least 10 regional measures from structural MRI, or voxels, for each person against a norm, and that called single regions in single people extreme by a cutoff.
For each we recorded the cutoff, any correction across the regions of one person, and the share of healthy people with at least one extreme deviation.
Corrections across regions in comparisons between groups did not count.
Preprints and published versions of one study were counted once.
The review was not planned in the pre-registration.

### 2.2 Brain scans

We used the public training and validation parts of OpenBHB, which combine T1-weighted scans of healthy people from ten studies, one scan per person, processed with one FreeSurfer pipeline [@dufumier2022].
The measures were cortical thickness, surface area and gray matter volume in each of the 68 regions of the Desikan atlas [@desikan2006], 204 in all.
For each measure we used the charts of our earlier study of calibration [@calibratecharts], which are generalized additive models for location, scale and shape [@rigby2005] with a Box-Cox t distribution, a smooth effect of age, an effect of sex and a random effect of site.
They were fitted with the R package *gamlss2* [@gamlss2].
Sites were divided into five folds by institution or study, and each site was scored by a chart that had not seen it.
People outside the 1st to 99th percentile of the chart's training ages were not scored, which left 3,882 of 3,984 (aged 6-88 in the full sample, mean age 25).
We tested the 18 sites with at least 45 people, 2,850 in all, which form 12 independent groups.

### 2.3 Blood tests

The National Health and Nutrition Examination Survey (NHANES) runs the same biochemistry profile on a new national sample in each round [@nhanes].
We used 19 tests in 10,545 healthy adults aged 20-79 from four rounds (2013-2014, 2015-2016, 2017-2018 and 2021-2023), with the definition of health of our earlier study [@verifyintervals].
Each round took a turn as the new site, with charts of the same kind fitted to the other three.
Laboratories round their results, so a value counted as anything it could have been rounded from.

### 2.4 Calibration to a new site

At each new site we drew 39 healthy local controls at random, and calibrated each chart's location and scale to them.
We used the method that did best with small samples in our earlier study [@calibratecharts].
It shrinks the site's estimates toward the chart, and allows for the uncertainty that remains after 39 controls.
The result is a two-sided p-value for each measure of a new person, which we also express as a z-score.
Smaller and larger samples of 19, 59 and 79 controls were secondary.

### 2.5 Corrections for multiple comparisons

Let a person have $m$ measures with p-values $p_1, \dots, p_m$.
Without a correction, a measure is flagged when $p_j < 0.05$, which is a z-score beyond 1.96.
We compared this with four corrections.

**Bonferroni** flags a measure when $p_j \le 0.05/m$.

**The correlation-adjusted cutoff** replaces $m$ with an effective number of measures, which is smaller when measures are correlated.
Let $Z$ be normal with the correlations $R$ between measures in healthy people, after age, sex and site are taken into account.
The cutoff $c$ and the effective number are given by

$$
P\left(\max_j |Z_j| > c\right) = 0.05, \qquad m_{\mathrm{eff}} = \frac{0.05}{2\,\Phi(-c)},
$$

where $\Phi$ is the normal distribution function, and a measure is flagged when $p_j \le 0.05/m_{\mathrm{eff}}$.
We found $c$ by simulation.
The method needs one table of correlations from the people behind the chart and no extra data from the new site.
It is close to the simulation method of Crawford and colleagues for test batteries [@crawford2007] and to the one-step resampling method of Westfall and Young [@westfall1993].
Quicker formulas for the effective number [@liji2005] are compared in Supplementary Section S3.

**Conformal** uses the local controls a second time.
Each control's score is their most extreme measure, and the cutoff is the second highest of the 39 scores.
The chart is recalibrated with the new person included, so that all 40 people are treated alike.
If the new person is healthy and drawn like the controls, they pass the cutoff in 2 of 40 cases, or 5%, on average over sets of controls, whatever the correlations or the shape of the chart [@bates2023; @timans2025].

**Benjamini-Hochberg** controls the FDR across one person's measures at 5% [@benjamini1995].

The first three aim to control the family-wise error rate (FWER), the chance that a person has at least one false positive.
Benjamini-Hochberg aims to control the expected share of a person's flagged measures that are false, which is proven only for unrelated and some positively related measures.
In a person with no abnormal measure the two are the same.
Bonferroni and the correlation-adjusted cutoff are the same for every person, while that of Benjamini-Hochberg depends on the person's other measures.

### 2.6 Evaluation

The FWER was the share of healthy people, other than the controls, with at least one flagged measure.
We drew controls 100 times at each scanning site and 200 times in each survey round, and averaged over sites with equal weight.
The target was 5%.

To measure sensitivity, we took a healthy person's results and moved one measure up or down by 3 standard deviations (SD), and by 2 and 4 SD as secondary analyses.
Sensitivity was the share of moved measures that were flagged.
We also moved 3 or 20 of the 204 brain measures at once, chosen at random.

Confidence intervals (CI) are 95% bootstrap intervals that resample groups of scanning sites, or the survey's sampling units.

The analysis was pre-registered before any result was computed [@panelplan], and amendments were dated.
It had three hypotheses.
The first was that more than 50% of healthy people have a false positive on the blood panel without a correction.
The second was that the correlation-adjusted cutoff is more sensitive than conformal, with blood tests deciding and brain scans able only to withdraw support.
The third was that conformal gains more over Bonferroni when measures are more correlated, tested in sets of 6 brain measures with all 3,882 people treated as one large site.
False positive rates and sensitivity for every method were planned as estimates without a hypothesis.
The plan put blood tests first in two of the three hypotheses.
We chose to lead with brain charts after seeing the results, because how to read one person's chart is an open question there.
Both datasets had been analyzed before for other questions, and error rates of single measures were known.
The plan also states a view held beforehand, that sites should share the correlations between measures, which the second hypothesis bears on.
Two further methods that combine the chart's people with the local controls are in Supplementary Section S2.

Three analyses are exploratory.
A dated amendment added two for the blood panel, one with 2,000 draws per round and one with values exactly as recorded, after a second calculation of the same results (Supplementary Section S4) had been seen and before the main rates were.
The third was added for this article.
We simulated how often a healthy person passes the cutoffs that studies use, 1.96 and 2.6 SD, from the correlations between measures, assuming that the chart is right at the new site.

## 3 Results

### 3.1 Most brain chart studies use no correction within a person

Of the 248 records, 61 flagged single regions in single people, and these were 53 separate studies.
Most used a cutoff of about 2 SD (33 studies) or 2.6 SD (13).
No correction across the person's regions was described in 48 of the 53 (Figure 1a).
Two more repeated the analysis with the FDR controlled within each person as a check [@wolfers2020; @wolfers2021], two used this as the main rule [@zabihi2019; @kumar2023], and one required a minimum cluster of voxels [@segal2026].
None reported how often healthy people have a false positive under different corrections.

Six studies reported how many healthy people had at least one measure beyond 1.96 SD [@haas2024; @bayer2025; @yu2025; @volkmer2026; @spaeth2026; @neu2026].
With 68 or more measures, between 51% and 80% had at least one in a given direction (Figure 1b).
Studies with other cutoffs reported similar shares [@segal2023; @lv2021].
In the study that required a minimum cluster, 22% of controls still had an unusually low and 61% an unusually high deviation [@segal2026].

![**Figure 1. How brain chart studies flag regions within a person.** (a) Correction used across the regions of one person in 53 studies. FDR, false discovery rate. (b) Share of healthy people with at least one unusually low or at least one unusually high measure, beyond 1.96 standard deviations, in the six studies that reported it at this cutoff. Studies with several types of measure appear more than once. The dotted line is the share expected if the measures were unrelated and the charts were right.](figures/fig1-current-practice.png)

### 3.2 Corrections keep false positives near 5% after calibration

Without a correction, 97.1% of healthy people had at least one false positive among the 204 brain measures after calibration (CI 96.2-97.7%), and 47.1% among the 19 blood tests (CI 46.0-48.2%; Figure 2).
The first hypothesis, that the share for blood tests exceeds 50%, was therefore contradicted.
It depends on rounding: in an exploratory analysis, the share was 54.8% when values were taken exactly as recorded.

All four corrections brought the FWER to between 3.5% and 4.9% on brain scans, and between 4.2% and 5.1% on blood tests.
The highest rate at any scanning site was 10.8%, with the correlation-adjusted cutoff, at a site with 52 people.

Correction did not replace calibration.
Before calibration, Bonferroni left 14.4% of healthy people with a false positive on brain scans on average, and 76.9% at the worst site.
On blood tests, where the rounds are more alike, it left 5.8%.

![**Figure 2. Healthy people with at least one false positive.** Averages over (a) 18 scanning sites and (b) four survey rounds, after calibration to 39 local controls (filled) and before it (open). Lines run from the lowest to the highest site. Conformal uses the local controls, so it has no value before calibration. The vertical line is the 5% target.](figures/fig2-healthy-people.png)

Common fixed cutoffs fall short of this (Table 1).
In healthy people simulated with the correlations between the 204 measures, 61% had at least one beyond 2.6 SD, and the average person had about 2.
A cutoff of 3.58 SD brought this to 5%.
With a single type of measure in 68 regions, the cutoff was about 3.3.
In the same simulation 98.6% passed 1.96 SD, close to the 97.1% observed in real people.

**Table 1. Healthy people beyond common cutoffs, and the cutoff that gives a family-wise error rate of 5%.** Simulated from the correlations between measures, assuming a chart that is right at the new site. This analysis is exploratory.

| Measures | Number | Any beyond 1.96 SD | Any beyond 2.6 SD | Correlation-adjusted cutoff | Bonferroni cutoff |
|---|---|---|---|---|---|
| Thickness, area and volume | 204 | 98.6% | 61.1% | 3.58 | 3.67 |
| Thickness | 68 | 86.9% | 34.4% | 3.31 | 3.38 |
| Surface area | 68 | 81.7% | 30.1% | 3.27 | 3.38 |
| Volume | 68 | 84.6% | 32.4% | 3.29 | 3.38 |
| Blood tests | 19 | 58.1% | 15.3% | 2.99 | 3.01 |

### 3.3 The cost is sensitivity to a single abnormal region

A single brain measure moved by 3 SD was flagged 83.3% of the time without a correction, 21.1% with Bonferroni and 23.9% with the correlation-adjusted cutoff (Figure 3a).
At 4 SD the last two found 56.2% and 60.0%, and at 2 SD 3.8% and 4.7%.
The cost was smaller for blood tests, with fewer comparisons: 82.3% without a correction, 45.5% with Bonferroni and 46.3% with the correlation-adjusted cutoff at 3 SD (Figure 3b).
With one abnormal measure, Benjamini-Hochberg was about as sensitive as Bonferroni (21.6% on brain scans and 46.1% on blood tests).

![**Figure 3. Sensitivity to one abnormal measure.** Share of measures flagged after one measure in a healthy person is moved by 2, 3 or 4 standard deviations (SD), for (a) brain scans and (b) blood tests, with 39 local controls. Points are offset slightly so that they can be told apart.](figures/fig3-sensitivity.png)

### 3.4 Correlation between regions decides which correction is most sensitive

The 204 brain measures acted like about 143 unrelated ones, and the 19 blood tests like about 18.
Allowing for correlation therefore had more to offer on brain scans.

The correlation-adjusted cutoff was more sensitive than conformal by 2.0 percentage points on blood tests (CI 1.1-2.6), which supported the second hypothesis.
This comparison first makes conformal's cutoff slightly stricter, so that neither method has an FWER above 5%; the difference before that step was 1.4 points.
The gain came almost entirely from two of the four rounds, and it was 1.4 points after the same step when the draws were increased from 200 to 2,000 per round (exploratory).
On brain scans it was also 2.0 points, but the interval included zero (CI -1.6 to 5.9).

The third hypothesis was also supported.
In sets of 6 brain measures, conformal was more sensitive than Bonferroni by 3.5 points when the measures were strongly correlated, and less sensitive by 2.5 points when they were nearly unrelated, a difference of 6.0 points (CI 5.0-7.2; Figure 4).

![**Figure 4. Sensitivity of conformal against Bonferroni in sets of 6 brain measures.** Each point is one of 408 sets, two for each measure, and some sets repeat. The horizontal axis is the effective number of measures, which is 6 when they are unrelated and lower when they are correlated. Above zero, conformal found more of the measures moved by 3 standard deviations. The third hypothesis compares the 51 most correlated sets with the 51 least correlated.](figures/fig4-correlation.png)

Conformal depends most on the number of controls.
With 19 controls it was less sensitive than Bonferroni on blood tests by 3.9 points, and it drew level at about 59 (Supplementary Figure S1).
Its FWER also varied more from one set of 39 controls to another: on brain scans we estimate that 90% of single sets give between 0.7% and 11.4%, against 3.4% to 6.6% with the correlation-adjusted cutoff.

### 3.5 Controlling the false discovery rate finds more when many regions are abnormal

With 20 of the 204 measures moved by 3 SD, Benjamini-Hochberg flagged 43.2% of them, against 23.9% with the correlation-adjusted cutoff (Figure 5a).
About 4% of its flags were false, within its 5% target.
However, 21.3% of people had at least one false positive, against 4.3% (Figure 5b).
With 3 measures moved the methods were close, at 24.8% and 23.9%.

![**Figure 5. Several abnormal measures in one brain scan.** (a) Share of the moved measures that are flagged, (b) share of people with at least one false positive and (c) average share of a person's flagged measures that are false, when 1, 3 or 20 of 204 measures are moved by 3 standard deviations. Without a correction, 83% of moved measures are flagged and 96% to 97% of people have a false positive. The horizontal lines mark 5%, which is the target for Bonferroni and the correlation-adjusted cutoff in (b) and for Benjamini-Hochberg in (c).](figures/fig5-several-regions.png)

### 3.6 Results depend on the far tails of the chart

Corrected cutoffs lie far out in the chart's tails, so they rely on its shape.
About 0.05% of single brain measures fell beyond the point meant for 0.025%, so healthy people had twice as many false positives under Bonferroni as intended, about 0.11 each instead of 0.05.
The FWER does not show this, because the extra ones fell in the same few people: those with any had about 3 on average, where about 1.4 would be expected (calculated from the average rates).
With charts based on a generalized gamma distribution, which fitted the tails less well, the FWER of the correlation-adjusted cutoff rose to 9.0% on brain scans and 8.6% on blood tests, and that of Bonferroni to 7.2% and 8.2%.
Conformal stayed at 4.7% and 5.0%.

## 4 Discussion

We found that a single cutoff, corrected for the number of regions, keeps false positives in one person's brain chart near 5%, once the chart is calibrated to the site.
Most studies that flag regions in single people use no such correction.
The correction has a cost: a region that has changed by 3 SD is then missed about three times in four.

None of the corrections is new.
Neuropsychology has compared similar methods for the scores of one person, and found that resampling methods, which allow for correlation, are more sensitive than Bonferroni [@huizenga2016; @zadelaar2017].
We found the same order on brain scans.
Those studies favored stepwise versions, which relax the cutoff after each measure is flagged.
We did not test them, and they would gain most when several regions are abnormal.
What we add is evidence that these corrections hold up in real people when the chart comes from elsewhere and only 39 local controls are available.

Our results do not call into question comparisons between patients and controls.
A study that counts extreme deviations in both groups already allows for the false positives, because healthy people have them too.
The problem arises when one person's map is read by itself, in a case description, a clinical report or a list of affected regions.
Uncorrected, such a map contains about 10 false positives among 204 measures in a healthy person.

Several studies kept a fixed cutoff because controlling the FDR sets a different one for each person, which makes people harder to compare [@wolfers2020; @segal2023; @ma2024].
This is a reason to avoid the FDR for that purpose, but not to avoid a correction.
Bonferroni and the correlation-adjusted cutoff are the same for everyone, so counts remain comparable between people.

The choice between corrections depends on the aim.
The correlation-adjusted cutoff is always looser than Bonferroni, so it finds more and has a higher FWER, which here was still below the 5% target.
It needs only a table of correlations.
Studies that publish a chart could share this table, and ours is available for the 204 measures.
Without one, Bonferroni loses about 3 percentage points of sensitivity.
Benjamini-Hochberg suits a person who is expected to have widespread change, such as atrophy in late disease, when a few false regions are acceptable.
Conformal suits a chart whose shape is in doubt, and works better with more than 39 controls.

We suggest the following for reading one person's brain chart.

- **Calibrate the chart to the site first.** A correction does not make up for a chart that fits badly.
- **Use one corrected cutoff for everyone.** For 204 cortical measures this is about 3.6 SD, and for 68 regions of one type about 3.3 SD, if the z-scores already allow for the small number of controls and the chart fits well in its tails.
- **Choose regions beforehand if the expected change is subtle.** A single region chosen in advance needs no correction, and a change of 3 SD in it is found about 83% of the time. A few chosen regions need a correction for those few only.
- **Control the FDR if many regions are likely to be abnormal,** and say that some of the regions shown may be false.
- **Report how many healthy people have at least one flagged region,** with the same cutoff, next to the number for patients.

There are several limitations.
First, we studied no patients.
We moved measures in healthy people by a known amount, one at a time or at random, while disease often changes neighboring regions together and by varying amounts.
Second, the results come from one atlas, one processing pipeline and a mostly young sample.
Finer atlases and voxels give more comparisons and need stricter cutoffs.
Third, the 18 scanning sites form only 12 independent groups, and differences between methods on brain scans are uncertain.
Fourth, the survey rounds of the blood panel come from one careful survey, and ordinary laboratories may differ more.
Fifth, the review used one database, and 35 records had no full text we could read.
It relied on main texts and not on supplements, so a few studies may describe a correction that we did not see.
Finally, the emphasis on brain charts was chosen after the results were known.

Altogether, brain charts can support statements about single regions in single people, provided the cutoff allows for how many regions were read.

## Data and Code Availability

OpenBHB is openly available at https://huggingface.co/datasets/benoit-dufumier/openBHB under CC BY-NC-SA 3.0 and the terms of its source studies.
NHANES files are public at https://wwwn.cdc.gov/nchs/nhanes/, for statistical reporting only.
The registered plan, amendments, all code, summary tables, the correlations between measures and the table of reviewed studies are in the folder projects/mmx76/P-0012-panel-false-alarms at https://github.com/sci-commons/public-test.
No data from individual people are shared.
Figures and tables of brain measures derive from OpenBHB and carry its license, and the Open Access Data Use Terms of the Brain Genomics Superstruct Project also apply to them.

## Use of AI

An AI system (Claude) wrote the plan, code, analyses, figures and this text at the direction of a person.
That person chose the question, the two datasets and the aim of controlling false positives across a whole panel, required calibration to the site, asked for conformal p-values, proposed Benjamini-Hochberg, and reviewed the plan before the data were analyzed.
A second AI agent recomputed the main results from the plan with its own code and random draws (Supplementary Section S4).
For the review, five AI agents each screened a fifth of the records, and the percentages and reasons cited here were checked against the full texts.
No record was screened twice.
No person has yet checked the numbers or the review.
[To be updated by the authors before submission, here and in the cover letter.]

## Author Contributions

[To be completed before submission.]

## Declaration of Competing Interests

[To be completed before submission.]

## Funding

[To be completed before submission.]

## Acknowledgements

Data were provided in part by the Brain Genomics Superstruct Project of Harvard University and the Massachusetts General Hospital, (Principal Investigators: Randy Buckner, Joshua Roffman, and Jordan Smoller), with support from the Center for Brain Science Neuroinformatics Research Group, the Athinoula A. Martinos Center for Biomedical Imaging, and the Center for Human Genetic Research.
20 individual investigators at Harvard and MGH generously contributed data to the overall project [@holmes2015].
[Other acknowledgements.]

## Supplementary Material

### S1. Search and selection for the review

The PubMed search was: (normative model\* OR normative modeling OR normative modelling OR brain charts) AND (deviation OR deviations OR centile OR centiles) AND (brain OR cortical), all in the title or abstract, from 2018 on.
Of 248 records, 82 had no normative model of regional structural MRI in people, 16 had fewer than 10 regions, 12 were not original studies, 35 had no full text that we could get from PubMed Central, and 42 never called a single region in a single person extreme by a cutoff, including one that flagged change between two visits.
The remaining 61 records were 53 studies.
Measures of similarity between regions that are built from thickness, area and volume were included.
The cutoffs were about 2 SD in 33 studies, about 2.6 SD in 13, the 5th or 95th centile in 4, an FDR of 5% alone in 2, and not stated in the main text of 1.
The table of all records is in the project folder (results/review_of_brain_chart_studies.tsv).

### S2. All methods

**Table S1. Family-wise error rate (FWER) and sensitivity of every method with 39 local controls.** Sensitivity is for one measure moved by 3 standard deviations. Averaged correlations use the mean of the chart's and the local controls' correlations. Averaged scores set the cutoff from both groups' most extreme measures, with equal weight.

| Method | Brain: FWER | Brain: sensitivity | Blood: FWER | Blood: sensitivity |
|---|---|---|---|---|
| No correction | 97.1% | 83.3% | 47.1% | 82.3% |
| Bonferroni | 3.5% | 21.1% | 4.2% | 45.5% |
| Benjamini-Hochberg | 3.9% | 21.6% | 4.3% | 46.1% |
| Correlation-adjusted | 4.6% | 23.9% | 4.4% | 46.3% |
| Conformal | 4.9% | 21.9% | 5.1% | 44.9% |
| Averaged correlations | 4.6% | 24.2% | 4.4% | 46.5% |
| Averaged scores | 4.9% | 24.4% | 4.9% | 47.5% |

The last two methods were planned as estimates, without a hypothesis.
They did as well as the others or slightly better, and need a test of their own.

For the second hypothesis, a method with an FWER above 5% was first given a stricter cutoff, in steps of 0.5%, until it was at 5%.
This applied only to conformal on blood tests (5.06%), and its sensitivity fell from 44.9% to 44.3%.

![**Figure S1. Sensitivity by number of local controls.** Share of single measures flagged after a move of 3 standard deviations, for (a) brain scans at the 9 sites large enough for every sample size and (b) blood tests. The vertical axes do not start at zero.](figures/figS1-local-controls.png)

### S3. Quicker formulas for the effective number of measures

Three formulas compute an effective number from the correlation table without simulation.
For the 204 brain measures, simulation gave about 143.
The formulas of Li and Ji [@liji2005] and Galwey [@galwey2009] gave about 111 and 102, and raised the FWER to 5.6% and 5.9%.
That of Nyholt [@nyholt2004] gave about 192, with an FWER of 3.6%.

### S4. Checks of the numbers

A second AI agent recomputed the main results from the plan, with its own code and random draws and without seeing the first results.
It used the same brain charts and fitted its own blood charts.

**Table S2. Main analysis and second calculation.** The second hypothesis is the correlation-adjusted cutoff minus conformal, and the third is the difference between strongly and weakly correlated sets, both in percentage points of sensitivity. Brackets are 95% confidence intervals.

| | Main analysis | Second calculation |
|---|---|---|
| Any false positive without a correction, blood | 47.1% (46.0-48.2) | 46.9% (46.1-47.8) |
| Any false positive without a correction, brain | 97.1% | 97.0% |
| Second hypothesis, blood | 2.0 (1.1 to 2.6), and 1.4 with 2,000 draws per round | 1.3 (0.1 to 2.4), with 6,000 draws per round |
| Second hypothesis, brain | 2.0 (-1.6 to 5.9) | 2.2 (-1.4 to 6.0) |
| Third hypothesis | 6.0 (5.0 to 7.2) | 6.2 (5.1 to 8.0) |

FWERs agreed to within 0.2 percentage points, and all three verdicts were the same.

Of the 1,096 main charts, 25 had stopped at the software's limit on fitting steps.
Refitting them moved no healthy person's score by more than 0.03 SD, and no method's average by more than 0.03 percentage points in the part of the analysis that was repeated.
