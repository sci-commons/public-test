# Code for P-0017

Written by: AI. Needs Python 3 with numpy, scipy, pandas and matplotlib, and FreeSurfer 7.4.1 for `measure.py`.

- `everyscan.py`, `simulate.py`, `test_code.py`: the plan's own code, unchanged.
- `get_lists.py`, `scan_list.py`: which scans, and when each person arrived.
- `setup_worker.sh`, `synthseg.sha256`, `measure.py`, `progress.py`, `compare.py`: SynthSeg on several machines, one result per scan, safe to restart. Each image is deleted once it is measured. The scans were taken from a shuffled list.
- `tables.py`: joins the measures to age, sex, site, group and order, and applies the rules on who is left out.
- `machines.py`: whether the type of machine, or measuring in batches, changed the measures (`CHECK-2026-12-23-machines.md`).
- `run_p0017.py`: both predictions and the estimates in section 6. `run_all.sh` runs every step of it, four at a time.
- `figures.py`, `information.py`: the figures and tables in `results/`.
- `paper_figures.py`, `sample.py`, `scans_by_comparison.py`: the figures and two summary tables of the manuscript. The last one splits the planned estimate of scans used by comparison, from the same runs.
- `recheck.py`: the second calculation, written by another AI agent from the plan alone.
- `made_up.py`, `test_run.py`: checks of the scripts above on made-up people.

```
export OPENBLAS_NUM_THREADS=1
python3 test_code.py; python3 test_run.py
python3 get_lists.py WORK; python3 scan_list.py WORK/lists WORK/meta WORK/scans.tsv
python3 measure.py WORK/scans.tsv WORK/volumes /tmp/p0017
bash get_abide.sh WORK/abide; python3 abide_sample.py WORK/abide WORK/abide_p0001.csv     # both from P-0001
python3 tables.py WORK/scans.tsv WORK/volumes WORK/meta WORK/abide WORK/abide_p0001.csv WORK/tables.npz
python3 machines.py WORK WORK/meta
bash run_all.sh WORK/tables.npz WORK/main; bash run_all.sh WORK/tables.npz WORK/nopan --without-pan; bash run_all.sh WORK/tables.npz WORK/machine --machine
python3 figures.py WORK/main WORK/nopan ../results; python3 information.py WORK/tables.npz ../results/information.tsv
python3 recheck.py run WORK          # expects the volumes in WORK/vol
```

`--without-pan` leaves out the Precision Aging Network, and `--machine` puts the processor type in the model. Everything in WORK is about single people and stays out of any repository.
