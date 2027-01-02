"""Scans used by each stopping rule in futile studies and in studies of 0.5 SD or more, for each comparison alone (plan, section 6, items 1 and 9).
Usage: python3 scans_by_comparison.py MAIN_OUT OUT.tsv     (MAIN_OUT holds h1.json and h1_calls.npz from run_p0017.py h1)"""
import json
import sys
import numpy as np

h = json.load(open(f"{sys.argv[1]}/h1.json")); z = np.load(f"{sys.argv[1]}/h1_calls.npz")
with open(sys.argv[2], "w") as o:
    o.write("comparison\tdifference in the whole dataset\tmeasures\tscans used, E-values, after every scan\tscans used, Wald's test, after every scan\tscans used, One check halfway\n")
    for n, v in h.items():
        d = np.abs(np.array(v["d"]))
        for label, w in (("below 0.5 SD", d < .5), ("0.5 SD or more", d >= .5)):
            if w.any():
                o.write(f"{n}\t{label}\t{w.sum()}\t" + "\t".join(f"{z[f'{n}|{m}|scans'][:, w].mean():.2f}" for m in ("every scan", "wald", "halfway")) + "\n")
