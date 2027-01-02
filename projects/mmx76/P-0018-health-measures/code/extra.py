"""Exploratory checks, chosen after the results were seen. Everything else is in analyze.py.

Run: python3 extra.py DATA_FOLDER RESULTS_FOLDER
How often does a $100,000 study do badly, also for deaths from heart disease or stroke, which are rarer? And how much
does the lightest shrinkage a study may choose matter? The plan
didn't give the range. analyze.py lets a study choose from 1 to about 30,000.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

import analyze
import compare
import model
from survey import BASE, BLOOD, EXAM, QUESTIONS, deaths, link, people


def who_is_complete(d):
    """People with every measure, and the rest."""
    complete, rows = d[BASE + QUESTIONS + EXAM + BLOOD].notna().all(axis=1), []
    for name, years in (("built on", analyze.EARLY), ("tested on", analyze.LATE)):
        for what, g in (("every measure", d[d.year.isin(years) & complete]), ("at least one gap", d[d.year.isin(years) & ~complete])):
            rows.append(dict(people_are=name, have=what, people=len(g), deaths=int(g.died10.sum()),
                             weighted_rate=np.average(g.died10, weights=g.weight)))
    return pd.DataFrame(rows)


if __name__ == "__main__":
    folder, out = sys.argv[1:3]
    years = analyze.EARLY + analyze.LATE
    d = link(people(folder, years), deaths(folder, years))
    who_is_complete(d).to_csv(Path(out) / "complete_counts.tsv", sep="\t", index=False, float_format="%.6g")
    todo, rows = [analyze.design(b, *s) for b in (analyze.SMALL, analyze.LARGE) for s in analyze.SETS], []
    for outcome, lightest in (("died10", 1), ("died10", 0.1), ("died10", 10), ("heart10", 1)):
        early, late = analyze.split(d, analyze.EARLY, analyze.LATE, outcome)
        model.fit.__defaults__ = (10.0 ** np.arange(np.log10(lightest), 4.6, 0.5),)
        shares = compare.run_draws(early, late, todo, analyze.SEED, 1000)
        for i, (kinds, n) in enumerate(todo):
            s, basics = shares[:, i], shares[:, i - i % len(analyze.SETS)]
            rows.append(dict(outcome=outcome, lightest_shrinkage=lightest, budget=(analyze.SMALL, analyze.LARGE)[i >= len(analyze.SETS)],
                             design=analyze.label(kinds), people=n, expected_deaths=n * np.average(early.y, weights=early.w),
                             mean_share=s.mean(), median_share=np.median(s), worse_than_guessing=np.mean(s < 0),
                             beats_basics=np.mean(s > basics)))
    t = pd.DataFrame(rows)
    t.to_csv(Path(out) / "extra.tsv", sep="\t", index=False, float_format="%.6g")
    print(t.round(4).to_string(index=False))
