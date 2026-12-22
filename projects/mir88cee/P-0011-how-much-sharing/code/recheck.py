"""Independent recomputation of the main analysis, written from the plan's text without importing the registered code.
Written by AI (Claude). python3 recheck.py <manylabs2018.rda>"""
import sys
import numpy as np, pyreadr
from scipy import stats
Z, ZP = stats.norm.ppf(.975), stats.norm.ppf(.9)

def run(t, seed, reps=4000, studies=5, levels=(0, .5, .75, 1.), skip=()):
    rng, rows = np.random.default_rng(seed), {}
    for q, g in t.groupby("analysis", observed=True):
        b, v = g.yi_d.to_numpy(float), g.vi_d.to_numpy(float)
        n = g.ni.to_numpy(float)
        w = 1 / v
        m = (w * b).sum() / w.sum()
        robust = np.sqrt((w**2 * (b - m)**2).sum()) / w.sum()     # allows for real differences between labs
        if q in skip or len(b) < 15 or abs(m) < 3.24 * robust:
            continue
        miss = [[] for _ in levels]
        for _ in range(reps):
            i = rng.choice(len(b), studies, replace=False)
            sig = np.abs(b[i]) / np.sqrt(v[i]) > Z
            if not sig.any():
                continue
            rest = np.ones(len(b), bool); rest[i] = False
            truth = (w * b)[rest].sum() / w[rest].sum()
            person = n[rest].sum() / w[rest].sum()                # variance contributed by one participant
            u = rng.random(studies)
            for k, s in enumerate(levels):
                j = i[sig | (u < s)]
                est = (w * b)[j].sum() / w[j].sum()
                size = (Z + ZP)**2 * (n[j].sum() / w[j].sum()) / est**2
                if est * truth <= 0:
                    miss[k].append(1.)
                else:
                    miss[k].append(stats_cdf(Z - abs(truth) / np.sqrt(person / size)))
        rows[q] = [np.mean(x) for x in miss]
    return rows

from math import erf
def stats_cdf(x): return .5 * (1 + erf(x / 2**.5))

def summary(rows):
    m = np.array(list(rows.values())); out = []
    for k in (1, 2):
        x = m[:, k] - m[:, 3]
        h = stats.t.ppf(.975, len(x) - 1) * stats.sem(x)
        out.append("%.2f (%.2f to %.2f)" % tuple(100 * a for a in (x.mean(), x.mean() - h, x.mean() + h)))
    return len(m), "half: " + out[0], "three quarters: " + out[1]

if __name__ == "__main__":
    t = pyreadr.read_r(sys.argv[1])["manylabs2018"]
    for seed in (1, 2, 3):
        print("seed", seed, *summary(run(t, seed)))
    odd = ("Savani.3a", "vanLange.1", "Hauser.1", "Hauser.4", "Tversky.1", "Rottenstreich.1")
    print("without questions whose variance is not about 4/n (exploratory):", *summary(run(t, 1, skip=odd)))
