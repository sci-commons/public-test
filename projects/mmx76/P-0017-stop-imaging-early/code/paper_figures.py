"""Figures of the P-0017 manuscript, from the summary tables only.

Usage: python3 paper_figures.py RESULTS_DIR FIGURES_DIR     (the simulated tables are read from simulated/ beside this file)
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

INK, SOFT, GRID = "#191919", "#5f5f5f", "#e4e4e4"
METHODS = {"every scan": ("E-values", "#257de0", "o"), "wald": ("Sequential t test", "#f47230", "s"), "halfway": ("One interim look", "#00b894", "^")}
COMPARISONS = {"autism": ("Autism", "#6b3fa0", "o"), "men or women": ("Sex", "#d9577f", "s"), "older or younger": ("Age", "#a07800", "D")}
WORDS = {"every scan": "E-values, after every scan", "wald": "Wald's test, after every scan", "halfway": "One check halfway"}
SIZE = "difference in the whole dataset, SD"
DOT = (0, (1, 2))
plt.rcParams.update({"font.size": 9, "font.family": ["Liberation Sans", "DejaVu Sans"], "axes.edgecolor": SOFT, "axes.labelcolor": INK, "text.color": INK,
                     "xtick.color": SOFT, "ytick.color": SOFT, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID,
                     "grid.linewidth": .6, "axes.axisbelow": True, "axes.titlesize": 9.5, "axes.titlelocation": "left", "axes.titlecolor": INK})


def save(fig, dst, name):
    fig.savefig(f"{dst}/{name}.png", dpi=300, facecolor="white"); plt.close(fig)


def key(m, **kw):
    n, c, k = METHODS[m]
    return Line2D([], [], color=c, marker=k, lw=2, ms=6, mec="white", mew=.7, label=n, **kw)


def legend(fig, handles, n=3):
    fig.legend(handles=handles, loc="outside upper center", ncol=n, frameon=False, labelcolor=INK, handlelength=2)


def simulated(here):
    """scans_by_true_difference.tsv: after the true difference, each method has four columns (difference, nothing, no answer, scans)."""
    a = np.loadtxt(f"{here}/simulated/scans_by_true_difference.tsv", delimiter="\t", skiprows=1)
    return a[:, 0], {m: a[:, 1 + 4 * i:5 + 4 * i] for i, m in enumerate(METHODS)}


def fig1(here, dst):
    d, s = simulated(here); w = d <= .85
    fig, ax = plt.subplots(1, 3, figsize=(7.4, 2.9), layout="constrained")
    for j, (col, mult, title, top) in enumerate(((1, 100, "(a) Stopped for futility (%)", 100), (0, 100, "(b) Difference declared (%)", 100), (3, 1, "(c) Average scans used", 128))):
        for m, (_, c, k) in METHODS.items():
            ax[j].plot(d[w], mult * s[m][w, col], color=c, marker=k, lw=2, ms=6, mec="white", mew=.7, clip_on=False, zorder=3)
        ax[j].axvline(.5, color=INK, lw=1, ls=DOT, zorder=1)
        ax[j].set(title=title, xlim=(0, .82), ylim=(0, top), xticks=[0, .2, .4, .6, .8], xlabel="True difference (SD)")
    ax[2].set_yticks([0, 32, 64, 96, 128]); legend(fig, [key(m) for m in METHODS]); save(fig, dst, "fig1-simulated")


def fig2(res, dst):
    a = pd.read_csv(f"{res}/main.tsv", sep="\t"); a = a[a["dataset choice"] == "with Precision Aging Network"]
    rows = [("All futile\ncomparisons", "doomed studies caught, %")] + [(f"{n}\n({k} of 10)", f"doomed studies caught, {c} ({k} of 10 measures doomed), %") for c, n, k in (("autism", "Autism", 10), ("men or women", "Sex", 9), ("older or younger", "Age", 1))]
    fig, (x, y) = plt.subplots(1, 2, figsize=(7.4, 3.3), layout="constrained", width_ratios=[1.05, 1])
    for i, (_, number) in enumerate(rows):
        for j, (m, (_, c, k)) in enumerate(METHODS.items()):
            r = a[(a.method == m) & (a.number == number)].iloc[0]; h = -i - .24 * (j - 1)
            x.plot([r.low, r.high], [h, h], color=c, lw=2, solid_capstyle="butt"); x.plot(r.estimate, h, k, color=c, ms=7, mec="white", mew=.8)
    x.axhline(-.5, color=SOFT, lw=.8); x.axvline(50, color=INK, lw=1, ls=DOT, zorder=1); x.grid(axis="y", visible=False); x.tick_params(axis="y", length=0)
    x.set(title="(a) By comparison", yticks=[-i for i in range(4)], xlim=(0, 100), ylim=(-3.5, .5), xlabel="Futile studies stopped before 128 scans (%)"); x.set_yticklabels([r[0] for r in rows], color=INK)
    b = pd.read_csv(f"{res}/figure2.tsv", sep="\t")
    for m, (_, c, k) in METHODS.items():
        t, v = b["scans done"], b[WORDS[m]]; at = t.isin([64, 96, 128] if m == "halfway" else [32, 64, 96, 128])
        y.plot(t, v, color=c, lw=2, drawstyle="steps-post" if m == "halfway" else "default"); y.plot(t[at], v[at], k, color=c, ms=7, mec="white", mew=.8, clip_on=False, zorder=3)
    y.set(title="(b) By number of scans", xlim=(0, 128), ylim=(0, 100), xticks=[0, 32, 64, 96, 128], xlabel="Scans done", ylabel="Futile studies stopped (%)")
    legend(fig, [key(m) for m in METHODS]); save(fig, dst, "fig2-futile-studies-stopped")


def fig3(here, res, dst):
    a = pd.read_csv(f"{res}/by_measure.tsv", sep="\t"); d, s = simulated(here); w = d <= 1.25
    fig, ax = plt.subplots(1, 2, figsize=(7.4, 3.3), layout="constrained", sharey=True)
    for x, m, t in zip(ax, ("every scan", "halfway"), ("(a) E-values", "(b) One interim look")):
        x.axvspan(0, .5, color="#f3f3f3", zorder=0); x.plot(d[w], 100 * s[m][w, 1], color=SOFT, lw=1.4, zorder=2)
        for c, (_, color, k) in COMPARISONS.items():
            r = a[a.comparison == c]
            x.scatter(r[SIZE].abs(), r[f"says nothing before 128 scans, {WORDS[m]}, %"], marker=k, s=44, color=color, edgecolor="white", linewidth=.8, zorder=3, clip_on=False)
        x.set(title=t, xlim=(0, 1.02), ylim=(0, 100), xlabel="Difference in the whole dataset (SD)", xticks=[0, .25, .5, .75, 1])
    ax[0].set_ylabel("Studies stopped for futility (%)"); ax[0].text(.25, 95, "futile", ha="center", color=SOFT)
    hs = [Line2D([], [], ls="none", marker=k, color=color, ms=7, mec="white", mew=.8, label=n) for n, color, k in COMPARISONS.values()]
    legend(fig, hs + [Line2D([], [], color=SOFT, lw=1.4, label="Simulated")], 4); save(fig, dst, "fig3-by-measure")


def fig4(res, dst):
    a = pd.read_csv(f"{res}/main.tsv", sep="\t"); a = a[a["dataset choice"] == "with Precision Aging Network"]
    rows = [("Real order, 24 comparisons", "real order"), ("Site by site, together", "site by site"), ("Site by site, autism", "site by site, autism"), ("Site by site, sex", "site by site, men or women"), ("Site by site, age", "site by site, older or younger")]
    fig, x = plt.subplots(figsize=(5.6, 2.9), layout="constrained")
    for i, (_, n) in enumerate(rows):
        for j, m in enumerate(("every scan", "wald")):
            r = a[(a.method == m) & (a.number == f"extra wrong calls per 100, {n}")].iloc[0]; h = -i - .26 * (j - .5); _, c, k = METHODS[m]
            x.plot([r.low, r.high], [h, h], color=c, lw=2, solid_capstyle="butt"); x.plot(r.estimate, h, k, color=c, ms=7, mec="white", mew=.8)
    x.axvline(0, color=SOFT, lw=1); x.axvline(5, color=INK, lw=1, ls=DOT); x.grid(axis="y", visible=False); x.tick_params(axis="y", length=0)
    x.set(yticks=[-i for i in range(5)], xlim=(-4, 6), ylim=(-4.5, .5), xlabel="Extra wrong conclusions per 100 studies"); x.set_yticklabels([r[0] for r in rows], color=INK)
    legend(fig, [key(m) for m in ("every scan", "wald")]); save(fig, dst, "fig4-order")


if __name__ == "__main__":
    res, dst = sys.argv[1:3]; here = os.path.dirname(os.path.abspath(__file__))
    fig1(here, dst); fig2(res, dst); fig3(here, res, dst); fig4(res, dst)
