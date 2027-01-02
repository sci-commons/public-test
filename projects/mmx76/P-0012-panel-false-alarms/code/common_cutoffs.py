"""Exploratory, added for the manuscript: how often a healthy person has at least one measure beyond the cutoffs that brain chart studies use, and the
cutoff that would bring this to 5%. Normal scores with the shared correlations, so the chart is taken as right at the new site. Written by AI (Claude).
    python3 common_cutoffs.py ../results"""
import sys
import numpy as np, pandas as pd
from scipy.special import ndtr
from scipy.stats import norm

CUTS = (1.96, 2., 2.6, 3.1)


def top(R, draws=400_000, seed=1):
    w, v = np.linalg.eigh(R); A = v * np.sqrt(np.clip(w, 0, None)); A /= np.sqrt((A ** 2).sum(1))[:, None]; g = np.random.default_rng(seed)
    return np.concatenate([np.abs(g.standard_normal((20_000, len(A))) @ A.T).max(1) for _ in range(draws // 20_000)])


def main(res):
    rows = []
    for panel in ("brain", "blood"):
        R = pd.read_csv(f"{res}/correlations_{panel}.tsv", sep="\t", index_col=0)
        sets = {"all": list(R)} | ({k: [c for c in R if c.endswith(k)] for k in ("thickness", "area", "volume")} if panel == "brain" else {})
        for name, c in sets.items():
            m = len(c); t = top(R.loc[c, c].to_numpy(float)); cut = np.quantile(t, .95)
            rows.append(dict(panel=panel, measures=name, number=m) | {f"any_beyond_{k:g}": (t > k).mean() for k in CUTS} | {f"expected_number_beyond_{k:g}": m * 2 * ndtr(-k) for k in CUTS}
                        | dict(cutoff_for_5_percent=cut, effective_number=.05 / (2 * ndtr(-cut)), bonferroni_cutoff=norm.isf(.025 / m)))
    pd.DataFrame(rows).to_csv(f"{res}/common_cutoffs.tsv", sep="\t", index=False, float_format="%.4g"); print(pd.DataFrame(rows).T.to_string())


if __name__ == "__main__":
    main(sys.argv[1])
