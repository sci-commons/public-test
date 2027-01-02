"""The registered numbers beside the second calculation. Run: python3 side_by_side.py RESULTS_FOLDER RECOMPUTED_TABLE"""
import sys
from pathlib import Path

import pandas as pd

out, second = Path(sys.argv[1]), pd.read_csv(sys.argv[2], sep="\t").set_index(["part", "row", "quantity"]).value
SAME_RANGE = " [check: lambda>=1]"                            # the second calculation with the first one's lightest shrinkage
rows = []
c = pd.read_csv(out / "counts.tsv", sep="\t").query("outcome == 'died10'")
for years, r in zip(("1999-2004", "2005-2008"), c.itertuples()):
    for what, q, v in (("people", "matched", r.people), ("deaths", "died within ten years", r.events), ("weighted rate", "weighted rate", r.weighted_rate)):
        rows.append((what, years, v, second["people", years, q], None))
for (_, r), name in zip(pd.read_csv(out / "tests.tsv", sep="\t").iterrows(), dict.fromkeys(k[1] for k in second.index if k[0] == "H")):
    for what, q, v in (("difference", "difference", r.difference), ("low", "lower 95%", r.low), ("high", "upper 95%", r.high)):
        rows.append((what, r.comparison, v, second["H", name, q], second["H" + SAME_RANGE, name, q]))
for r in pd.read_csv(out / "designs.tsv", sep="\t").itertuples():
    name = f"${r.budget:,} {r.design.replace(' + ', '+')}"
    for what, q, v in (("share explained", "share explained", r.share_explained), ("C statistic", "C statistic", r.c_statistic)):
        rows.append((what, name, v, second["share", name, q], second["share" + SAME_RANGE, name, q]))
t = pd.DataFrame(rows, columns=["number", "of", "registered", "second", "second_same_shrinkage_range"])
t.to_csv(out / "second-calculation.tsv", sep="\t", index=False, float_format="%.6g")
print(t.round(4).to_string(index=False))
