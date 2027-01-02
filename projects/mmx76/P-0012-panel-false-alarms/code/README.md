# Code for P-0012: false alarms across a panel of tests

Written by: AI (Claude). No data are kept here. The scripts read from and write to folders you name, outside the repository.

**Locked with the plan.** Written and tested on made-up data before any real file was opened, and not changed since.

| File | What it does |
|---|---|
| `panel.py` | Bonferroni, BH, conformal, the effective number of tests, the two middle options, and the site adjustment for made-up panels |
| `site_bct.py` | The same site adjustment for real charts (BCT and GG), with P-0008's refits |
| `panels.py` | Runs every method on one site, healthy and with one test pushed. Picks related and unrelated panels. The measures for H2 and H3 |
| `decide.py` | The three decision rules, and the rule for which method to use |
| `simulate.py`, `simulate_h2.py`, `simulate_middle.py` | The plan's simulations. Their tables are in `simulated/` |
| `test_code.py` | Tests on made-up numbers |

**Added after the lock.**

| Step | File |
|---|---|
| NHANES to one row per person with all 19 tests | `load_blood.py` |
| Charts and the z-scores behind the reference correlations | `fit_blood.R`, `fit_brain.R` |
| Charts, people and correlations of one panel in one file | `panel_data.py` |
| The locked site adjustment for many draws at once | `batch.py` |
| Every method at every site and size | `run_panels.py` |
| Everyone adjusted to their whole site, for H3 and H2's interval | `pools.py` |
| Everyone in a survey round scored, as a check | `everyone.py` |
| The two exploratory checks of `AMENDMENT-2026-12-23-checks.md` | `more_draws.py` |
| Hypotheses and all tables in `results/` | `summarise.py` |
| Charts that stopped at the iteration limit, refitted | `refit_stopped.R` |
| Small tables that need no new run | `finish_tables.py` |
| The plan's simulations with a new seed | `again.py` |
| *gamlss2* blood charts against the original *gamlss* | `check_blood_charts.R` |
| Made-up people in the layout of the real tables, and tests | `made_up.py`, `test_real.py` |
| For the manuscript: the table of reviewed studies, common cutoffs in healthy people (exploratory), and the figures | `review_table.py`, `common_cutoffs.py`, `paper_figures.py` |

## Running it

`N` and `B` are private folders for the blood and brain tables, and `O` a private folder for the rates of each draw. Python needs the code folders of this project and of P-0008 on its path.

```
export OMP_NUM_THREADS=1 PYTHONPATH=$PWD:../../P-0008-calibrate-brain-chart/code P0008=../../P-0008-calibrate-brain-chart/code
python3 test_code.py && python3 test_real.py
python3 ../../P-0007-verify-reference-interval/code/nhanes_data.py        # downloads NHANES to NHANES_DIR
python3 load_blood.py $N
OPENBHB_DIR=... python3 $P0008/load_openbhb.py $P0008/institutions.csv $B
Rscript fit_blood.R $N/blood.csv $N/tests.txt $N $P0008
Rscript fit_brain.R $B/people.csv $B/measures.txt $B $P0008
for p in "blood $N" "brain $B"; do python3 panel_data.py $p; python3 pools.py $p; python3 run_panels.py $p $O; done
python3 everyone.py $N $O
python3 more_draws.py $N $O many; python3 more_draws.py $N $O as_recorded
python3 summarise.py $B $N $O ../results
Rscript refit_stopped.R brain $B $P0008; Rscript refit_stopped.R blood $N $P0008
Rscript check_blood_charts.R $N/blood.csv $N/tests.txt 2017-2018 ../results/check_blood_charts.tsv $P0008
python3 finish_tables.py $B $N $O ../results
```

It takes about four hours on four cores, and every long step picks up where it stopped.

Run on 23 December 2026 with Python 3.13, numpy, scipy and pandas, and R 4.3.3 with *gamlss2* at commit `f34c742` (versions in `../results/versions.txt`).
