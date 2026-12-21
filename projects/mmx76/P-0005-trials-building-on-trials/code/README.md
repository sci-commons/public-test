# Code for the P-0005 analysis

Written by: AI (Claude), run on 2026-12-21. It reports the plan in [`../PREREGISTRATION.md`](../PREREGISTRATION.md); the manuscript is in `manuscripts/P-0005-trials-building-on-trials/`.

No data are kept here. Every script reads from and writes to folders you name, outside the repository (for example `~/sci-commons-data/p0005/`).

## Run order

```
python3 dl.py            raw/studies.jsonl          # ClinicalTrials.gov API v2, ~3 minutes
python3 dl_itypes.py     raw/itypes.jsonl           # intervention types, for S4
python3 parse_ctgov.py   raw/studies.jsonl work/trials.pkl work/pmids.txt raw/itypes.jsonl
python3 fetch_openalex.py work/pmids.txt raw/openalex.jsonl      # OpenAlex, ~10 minutes, no key
python3 m1_build.py      work/trials.pkl raw/openalex.jsonl work/m1_main.pkl main   # also S2, S4, S6
python3 validation_sheet.py work/m1_main.pkl work/val_sheet.txt work/val_pairs.tsv  # 200 pairs, seed 5005
# rate the sheet (rubric in the manuscript's Methods) into work/val_ratings.tsv, before the next step
python3 m1_outcomes.py   work/m1_main.pkl main work/pairs_main.tsv work/val_ratings.tsv work/val_pairs.tsv
python3 m1_outcomes.py   work/m1_main.pkl S1 work/pairs_S1.tsv   # S3 and S5 the same way; S2, S4, S6 from their own build with "main"
Rscript m1_models.R      work/pairs_main.tsv main 1             # H2 and H3; one fit per sample
python3 m2_cumulative.py <clone of github.com/wviechtb/metadat at 87ece4b> work/m2_results.tsv
python3 m2_review_checks.py <same metadat clone> work/m2_checks.tsv   # exploratory, added after the AI review (Table 6)
```

Versions used: Python 3.13 with numpy 2.5, pandas 3.0, scipy 1.18 and pyreadr; R 4.3.3 with lme4 1.1-35.1.
Records were downloaded once, on 2026-12-21 between 06:21 and 06:24 UTC; OpenAlex was queried between 06:25 and 06:35 UTC the same day. Rerunning on a later date gives a slightly different sample.

## Checks run

- `m2_review_checks.py` (added 2026-12-21, after the AI review; not pre-registered) imports the functions of `m2_cumulative.py` unchanged; `m2_cumulative.py` gained only a `main()` guard, and its output was compared byte for byte with the first run.

- `m2_cumulative.py` reproduces the standard two-sided Lan-DeMets O'Brien-Fleming boundaries for five equally spaced looks (4.877, 3.357, 2.680, 2.290, 2.031), and prints them at the end of every run.
- `parse_ctgov.py` lists the 22 excluded intervention terms that occur in the download; all 22 do.

The trial and publication identifiers, the validation ratings and the per-trial tables are not committed, because this repository holds no data or derived tables (AGENTS.md); the scripts regenerate them.
