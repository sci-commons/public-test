"""P-0005 M2 (exploratory): cumulative random-effects meta-analysis with a Lan-DeMets O'Brien-Fleming
boundary on the 12 metadat datasets fixed in the pre-registration. Usage: m2_cumulative.py <metadat clone> <out.tsv>"""
import sys, pathlib, numpy as np, pandas as pd, pyreadr
from scipy.stats import norm
ALPHA, POWER, RRR = 0.05, 0.80, 0.20
# dataset -> (treated events, treated n, control events, control n); first binary outcome listed in each .Rd
SETS = {
 'anand1999': lambda d: (d.ai, d.n1i, d.ci, d.n2i),
 'bcg': lambda d: (d.tpos, d.tpos + d.tneg, d.cpos, d.cpos + d.cneg),
 'collins1985b': lambda d: (d['pre.xti'], d['pre.nti'], d['pre.xci'], d['pre.nci']),
 'damico2009': lambda d: (d.xt, d.nt, d.xc, d.nc),
 'dorn2007': lambda d: (d['x.a'], d['n.a'], d['x.p'], d['n.p']),
 'egger2001': lambda d: (d.ai, d.n1i, d.ci, d.n2i),
 'karner2014': lambda d: (d['tiotropium.exa'], d['tiotropium.total'], d['placebo.exa'], d['placebo.total']),
 'laopaiboon2015': lambda d: (d.ai, d.n1i, d.ci, d.n2i),
 'lau1992': lambda d: (d.ai, d.n1i, d.ci, d.n2i),
 'lee2004': lambda d: (d.ai, d.n1i, d.ci, d.n2i),
 'li2007': lambda d: (d.ai, d.n1i, d.ci, d.n2i),
 'nielweise2007': lambda d: (d.ai, d.n1i, d.ci, d.n2i)}

def logrr(a, n1, c, n2):
    a, n1, c, n2 = (np.asarray(x, float) for x in (a, n1, c, n2))
    z = (a == 0) | (c == 0) | (a == n1) | (c == n2)          # any zero cell
    a, c = a + 0.5 * z, c + 0.5 * z; n1, n2 = n1 + z, n2 + z     # 0.5 to all four cells
    return np.log((a / n1) / (c / n2)), 1 / a - 1 / n1 + 1 / c - 1 / n2

def dl(y, v):
    w = 1 / v; mf = np.sum(w * y) / w.sum(); k = len(y)
    q = np.sum(w * (y - mf) ** 2)
    t2 = max(0.0, (q - (k - 1)) / (w.sum() - np.sum(w ** 2) / w.sum())) if k > 1 else 0.0
    wr = 1 / (v + t2); mr = np.sum(wr * y) / wr.sum()
    return mr, 1 / wr.sum(), 1 / w.sum(), t2

def spend(t):  # Lan-DeMets O'Brien-Fleming-type, alpha/2 spent on each side (as in ldbounds and gsDesign)
    return 2 * (2 - 2 * norm.cdf(norm.ppf(1 - ALPHA / 4) / np.sqrt(t)))

def boundaries(ts, ngrid=4001):
    """Two-sided symmetric group-sequential boundaries at information fractions ts (increasing, last may be 1)."""
    bs, prev_t, prev_a = [], 0.0, 0.0
    grid = dens = None
    for t in ts:
        a = spend(min(t, 1.0)); inc = a - prev_a
        if grid is None:
            b = norm.ppf(1 - inc / 2) if inc > 1e-15 else 8.0
            g = np.linspace(-b, b, ngrid); f = norm.pdf(g)
        else:
            s = np.sqrt(t); sp = np.sqrt(prev_t); dt = t - prev_t
            dz = grid[1] - grid[0]; wts = dens * dz
            def tail(b):  # P(|Z_t| >= b, continued so far)
                m = grid * sp / s; sd = np.sqrt(dt) / s
                return np.sum(wts * (norm.sf((b - m) / sd) + norm.cdf((-b - m) / sd)))
            if inc <= 1e-15: b = 8.0
            else:
                lo, hi = 0.0, 10.0
                for _ in range(80):
                    mid = (lo + hi) / 2
                    (lo, hi) = (mid, hi) if tail(mid) > inc else (lo, mid)
                b = hi
            g = np.linspace(-b, b, ngrid)
            m = grid[None, :] * sp / s; sd = np.sqrt(dt) / s
            f = (norm.pdf((g[:, None] - m) / sd) / sd * wts[None, :]).sum(1)
        bs.append(b); grid, dens, prev_t, prev_a = g, f, t, a
    return np.array(bs)

def run(name, df):
    a, n1, c, n2 = (np.asarray(x, float) for x in SETS[name](df))
    yr = np.asarray(df['year'], float)
    o = np.argsort(yr, kind='stable'); a, n1, c, n2, yr = a[o], n1[o], c[o], n2[o], yr[o]
    y, v = logrr(a, n1, c, n2); n = n1 + n2; acc = np.cumsum(n)
    pc = c.sum() / n2.sum(); pe = pc * (1 - RRR); pbar = (pc + pe) / 2
    ris = 4 * (norm.ppf(1 - ALPHA / 2) + norm.ppf(POWER)) ** 2 * pbar * (1 - pbar) / (pc - pe) ** 2
    _, vr, vf, _ = dl(y, v); D2 = max(0.0, (vr - vf) / vr); ris_adj = ris / (1 - D2) if D2 < 1 else np.inf
    zs, ests = [], []
    for k in range(1, len(y) + 1):
        mr, vR, _, _ = dl(y[:k], v[:k]); zs.append(mr / np.sqrt(vR)); ests.append(mr)
    t = acc / ris_adj
    K = int(np.argmax(t >= 1)) + 1 if (t >= 1).any() else len(t)   # looks up to and including first t>=1
    bs = boundaries(np.minimum(t[:K], 1.0))
    concl = kind = None
    for k in range(K):
        if abs(zs[k]) >= bs[k]: concl, kind = k, ('crossed, RR below 1' if zs[k] < 0 else 'crossed, RR above 1'); break
        if t[k] >= 1: concl, kind = k, 'futility (information size reached)'; break
    row = dict(dataset=name, trials=len(y), participants=int(n.sum()), first_year=int(yr[0]), last_year=int(yr[-1]),
               control_rate=round(pc, 4), D2=round(D2, 3), ris_adj=round(ris_adj), final_rr=round(float(np.exp(ests[-1])), 3),
               final_z=round(float(zs[-1]), 3), info_fraction_final=round(float(t[-1]), 3), conclusion=kind or 'none',
               conclusion_trial=(concl + 1) if concl is not None else None,
               conclusion_year=int(yr[concl]) if concl is not None else None,
               boundary_at_conclusion=round(float(bs[concl]), 3) if concl is not None else None,
               z_at_conclusion=round(float(zs[concl]), 3) if concl is not None else None)
    if concl is not None:
        later = yr > yr[concl]
        row.update(trials_after=int(later.sum()), participants_after=int(n[later].sum()))
    else:
        row.update(trials_after=0, participants_after=0)
    return row

def main():
    root = pathlib.Path(sys.argv[1])
    rows = []
    for s in SETS:
        df = list(pyreadr.read_r(str(root / 'data' / f'dat.{s}.rda')).values())[0]
        rows.append(run(s, df))
    out = pd.DataFrame(rows); out.to_csv(sys.argv[2], sep='\t', index=False)
    print(out.to_string())
    print('total trials', out.trials.sum(), 'participants', out.participants.sum(),
      'concluded', (out.conclusion != 'none').sum(), 'check 5 equal looks', boundaries([.2,.4,.6,.8,1.]).round(3), 'trials after', out.trials_after.sum(),
          'participants after', out.participants_after.sum())

if __name__ == '__main__':
    main()
