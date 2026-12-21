"""P-0005 M2, exploratory checks added after the AI review of 2026-12-21 (not pre-registered).
Usage: m2_review_checks.py <metadat clone at 87ece4b> <out.tsv>

For each meta-analysis whose boundary was crossed in the pre-registered analysis (m2_cumulative.py), it reports:
  1. the boundary crossing again, after keeping only trials of the original comparison where metadat variables
     allow it (anand1999: no aspirin in either arm and high or moderate intensity; karner2014: dry-powder inhaler);
  2. the boundary crossing again, keeping only trials with adequate allocation concealment (damico2009, `conceal` = 1);
  3. the inverse-variance fixed-effect risk ratio and Z at the crossing trial, as a check on crossings that the
     random-effects weights alone produce;
  4. the trials published after the crossing year, split into those published 1 or 2 years after it (which were
     probably enrolling already) and 3 or more years after it.
Later trials are counted once each: rows with the same name and year are one multi-arm trial (anand1999 lists
Breddin 1980, McEnany 1982 and ATACS 1990 once per comparison), and an arm shared by two rows is counted once.
Everything else (ordering, zero cells, boundary, information size) is exactly as in m2_cumulative.py."""
import sys, pathlib, numpy as np, pandas as pd, pyreadr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from m2_cumulative import SETS, logrr, dl, boundaries, run  # noqa: E402

NAME = {'anand1999': 'study', 'karner2014': 'study', 'lau1992': 'trial', 'li2007': 'study',
        'damico2009': 'study', 'dorn2007': 'study', 'lee2004': 'study'}
SUBSETS = {
    'anand1999': ('same comparison: no aspirin, high or moderate intensity',
                  lambda d: (d['asp.t'] == 0) & (d['asp.c'] == 0) & d.intensity.isin(['high', 'moderate'])),
    'karner2014': ('same comparison: dry-powder inhaler', lambda d: d.inhaler == 'dry powder'),
    'damico2009': ('adequate allocation concealment', lambda d: d.conceal == 1),
}
LAG = 3  # years after the crossing year from which a trial is counted as published "3 or more years after"


def detail(name, df):
    """Re-trace the pre-registered analysis and return the crossing trial with the extra checks."""
    a, n1, c, n2 = (np.asarray(x, float) for x in SETS[name](df))
    yr = np.asarray(df['year'], float); study = np.asarray(df[NAME[name]] if name in NAME else df.index)
    o = np.argsort(yr, kind='stable'); a, n1, c, n2, yr, study = a[o], n1[o], c[o], n2[o], yr[o], study[o]
    y, v = logrr(a, n1, c, n2); n = n1 + n2
    row = run(name, df)
    if row['conclusion_trial'] is None:
        return row, None
    k = int(row['conclusion_trial'])                         # 1-based crossing trial
    w = 1 / v[:k]; fe = np.sum(w * y[:k]) / w.sum(); se = np.sqrt(1 / w.sum())
    mr, vr, _, _ = dl(y[:k], v[:k])
    row.update(crossing_trial_name=study[k - 1], crossing_trial_n=int(n[k - 1]),
               dl_rr_at_crossing=round(float(np.exp(mr)), 3),
               fe_rr_at_crossing=round(float(np.exp(fe)), 3),
               fe_ci_at_crossing=f"{np.exp(fe - 1.96 * se):.2f} to {np.exp(fe + 1.96 * se):.2f}",
               fe_z_at_crossing=round(float(fe / se), 3))
    cy = yr[k - 1]; later = yr > cy; late3 = yr >= cy + LAG
    arms = pd.DataFrame(dict(study=study, year=yr, a=a, n1=n1, c=c, n2=n2))

    def count(mask):  # distinct trials and participants, shared arms once
        t = arms[mask]; trials = t.groupby(['study', 'year']).ngroups
        uniq = set()
        for r in t.itertuples():
            uniq.add((r.study, r.year, 'T', r.a, r.n1)); uniq.add((r.study, r.year, 'C', r.c, r.n2))
        return trials, int(sum(u[4] for u in uniq))
    row['trials_after'], row['participants_after'] = count(later)
    row['after_1to2y_trials'], row['after_1to2y_participants'] = count(later & ~late3)
    row['after_3plus_trials'], row['after_3plus_participants'] = count(late3)
    lst = pd.DataFrame(dict(study=study[later], year=yr[later].astype(int), participants=n[later].astype(int)))
    return row, lst


def main():
    root = pathlib.Path(sys.argv[1]); rows = []
    for s in SETS:
        df = list(pyreadr.read_r(str(root / 'data' / f'dat.{s}.rda')).values())[0]
        row, lst = detail(s, df); row['analysis'] = 'pre-registered'; rows.append(row)
        if lst is not None:
            print(f'\n== {s}: crossed at {row["crossing_trial_name"]} ({row["conclusion_year"]}); later trials:')
            print(lst.to_string(index=False))
        if s in SUBSETS:
            label, f = SUBSETS[s]; sub = df[f(df)].reset_index(drop=True)
            r2, lst2 = detail(s, sub); r2['analysis'] = label; rows.append(r2)
            print(f'-- {s} restricted to {label}: {len(sub)} of {len(df)} rows, conclusion {r2["conclusion"]}')
            if lst2 is not None:
                print(lst2.to_string(index=False))
    out = pd.DataFrame(rows)
    keep = ['dataset', 'analysis', 'trials', 'participants', 'conclusion', 'conclusion_trial', 'conclusion_year',
            'crossing_trial_name', 'crossing_trial_n', 'boundary_at_conclusion', 'z_at_conclusion', 'dl_rr_at_crossing',
            'fe_rr_at_crossing', 'fe_ci_at_crossing', 'fe_z_at_crossing', 'trials_after', 'participants_after',
            'after_1to2y_trials', 'after_1to2y_participants', 'after_3plus_trials', 'after_3plus_participants']
    out = out[[c for c in keep if c in out]]
    out.to_csv(sys.argv[2], sep='\t', index=False)
    pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30)
    print('\n', out[out.conclusion != 'none'].to_string(index=False))


if __name__ == '__main__':
    main()
