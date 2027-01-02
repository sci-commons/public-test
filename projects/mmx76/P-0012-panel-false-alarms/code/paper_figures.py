"""Figures of the P-0012 manuscript, from summary tables only. Written by AI (Claude).
    python3 paper_figures.py ../results figures_dir"""
import sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np, pandas as pd
from matplotlib.lines import Line2D

INK, SOFT, GRID, GRAY, BLUE, ORANGE = "#191919", "#5f5f5f", "#e4e4e4", "#8a8a8a", "#257de0", "#f47230"
M = {"Ordinary flags": ("No correction", GRAY, "o"), "Bonferroni": ("Bonferroni", ORANGE, "s"), "Benjamini-Hochberg": ("Benjamini-Hochberg", "#6a4ce2", "D"),
     "Borrowed correlations": ("Correlation-adjusted", BLUE, "o"), "Conformal": ("Conformal", "#008a17", "^")}
plt.rcParams.update({"font.size": 9, "font.family": ["Liberation Sans", "DejaVu Sans"], "axes.edgecolor": SOFT, "axes.labelcolor": INK, "text.color": INK, "xtick.color": SOFT, "ytick.color": SOFT,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": .6, "axes.axisbelow": True})
save = lambda fig, dst, name: (fig.savefig(f"{dst}/{name}.png", dpi=300, facecolor="white"), plt.close(fig))
title = lambda ax, t: ax.set_title(t, loc="left", fontsize=9.5)
mark = lambda m, **k: Line2D([], [], color=M[m][1], marker=M[m][2], ms=6, mec="white", mew=.6, label=M[m][0], **k)


def fig1(res, dst):
    """What studies do within a person, and how many healthy people they flag."""
    t = pd.read_csv(f"{res}/review_of_brain_chart_studies.tsv", sep="\t", dtype=str, keep_default_na=False); t = t[(t.status == "FLAG") & (t.counted_as == "")]; n = t.correction_within_person.value_counts()
    k = ["none", "none, with FDR as a check", "FDR", "minimum cluster size"]; assert n[k].sum() == len(t)
    fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.1), width_ratios=(1, 1.25), layout="constrained"); y = np.arange(4)[::-1]
    a.barh(y, n[k], color=GRAY, height=.55); [a.text(n[c] + .8, i, n[c], va="center") for i, c in zip(y, k)]
    a.set(yticks=y, xlim=(0, 55), xlabel=f"Number of studies (of {len(t)})"); a.set_yticklabels(["None", "None; FDR as a check", "FDR within the person", "Minimum cluster size"], color=INK); a.grid(axis="y", visible=False); title(a, "(a) Correction across one person's regions")
    h = pd.read_csv(f"{res}/healthy_people_with_any_flag.tsv", sep="\t"); x = np.arange(1, 241); b.plot(x, 100 * (1 - .975 ** x), color=SOFT, lw=1.3, ls=(0, (1, 1.6)))
    b.text(150, 100.5, "if measures were unrelated", ha="center", va="bottom", fontsize=8, color=SOFT)
    for d, c, e, mk, l in (("low", INK, "white", "v", "Any unusually low"), ("high", "white", INK, "^", "Any unusually high")): q = h[h.direction == d]; b.scatter(q.measures, q.percent, s=46, facecolor=c, marker=mk, edgecolor=e, linewidth=.9, label=l, zorder=3)
    b.set(xlim=(0, 245), ylim=(0, 108), xlabel="Measures per person", ylabel="Healthy people with\nat least one (%)", yticks=[0, 25, 50, 75, 100]); b.legend(loc="lower right", frameon=False, fontsize=8, handletextpad=.3); title(b, "(b) Healthy people beyond 1.96 SD in six studies")
    save(fig, dst, "fig1-current-practice")


def fig2(res, dst):
    """Healthy people with at least one extreme deviation, before and after calibration, with and without a correction."""
    t = pd.read_csv(f"{res}/methods.tsv", sep="\t"); t = t[t.local_people == 39]; u = pd.read_csv(f"{res}/before_adjustment.tsv", sep="\t"); y = np.arange(len(M))[::-1]
    fig, axs = plt.subplots(1, 2, figsize=(9, 2.9), sharey=True, layout="constrained")
    for ax, p, ti in zip(axs, ("brain", "blood"), ("(a) Brain scan, 204 measures", "(b) Blood panel, 19 tests")):
        ax.axvline(5, color=INK, lw=1, zorder=1)
        for i, (m, (_, c, _)) in zip(y, M.items()):
            r = t[(t.panel == p) & (t.method == m)].iloc[0]; lo, hi, v = 100 * r.lowest_site, 100 * r.highest_site, 100 * r.false_alarms
            ax.hlines(i - .13, lo, hi, color=c, lw=2, alpha=.5); ax.scatter(v, i - .13, s=52, color=c, edgecolor="white", linewidth=.7, zorder=3)
            right = max(hi, v); ax.text(right + 1.8, i - .13, f"{v:.1f}%", va="center", fontsize=8.5) if right < 90 else ax.text(lo - 1.8, i - .13, f"{v:.1f}%", va="center", ha="right", fontsize=8.5)
            if m in u: q = 100 * u[u.panel == p][m]; ax.scatter(q.mean(), i + .2, s=40, facecolor="white", edgecolor=c, linewidth=1.5, zorder=3); ax.hlines(i + .2, q.min(), q.max(), color=c, lw=1, alpha=.6, ls=(0, (2, 1.5)))
        ax.set(xlim=(0, 104), yticks=y, ylim=(-.6, 4.6)); ax.set_yticklabels([v[0] for v in M.values()], color=INK); ax.grid(axis="y", visible=False); title(ax, ti); ax.set_xlabel("Healthy people with at least one false positive (%)")
    fig.legend(handles=[Line2D([], [], color=SOFT, marker="o", ms=6.5, mec="white", lw=2, label="After calibration to 39 local controls"), Line2D([], [], color=SOFT, marker="o", mfc="white", ms=6, lw=1, ls=(0, (2, 1.5)), label="Before calibration"), Line2D([], [], color=INK, lw=1, label="5% target")], loc="outside lower center", ncols=3, frameon=False, fontsize=8)
    save(fig, dst, "fig2-healthy-people")


def fig3(res, dst):
    """One abnormal region: how often it is found, by how far off it is."""
    t = pd.read_csv(f"{res}/methods.tsv", sep="\t"); t = t[t.local_people == 39]; x = [2, 3, 4]; fig, axs = plt.subplots(1, 2, figsize=(8, 3.1), sharey=True, layout="constrained")
    for ax, p, ti in zip(axs, ("brain", "blood"), ("(a) Brain scan, 204 measures", "(b) Blood panel, 19 tests")):
        for j, m in enumerate(("Ordinary flags", "Bonferroni", "Conformal", "Borrowed correlations")):
            r = t[(t.panel == p) & (t.method == m)].iloc[0]; ax.plot(np.array(x) + (j - 1.5) * .03 * (m != "Ordinary flags"), [100 * r[f"caught_{k}_sd"] for k in x], color=M[m][1], marker=M[m][2], lw=1.8, ms=6.5, mec="white", mew=.7)
        ax.set(xticks=x, xlim=(1.8, 4.2), ylim=(0, 100), xlabel="Size of the change in one measure (SD)"); ax.set_xticklabels(["2", "3", "4"]); title(ax, ti)
    axs[0].set_ylabel("Sensitivity (%)"); fig.legend(handles=[mark(m, lw=1.8) for m in ("Ordinary flags", "Bonferroni", "Conformal", "Borrowed correlations")], loc="outside lower center", ncols=4, frameon=False, fontsize=8); save(fig, dst, "fig3-sensitivity")


def fig5(res, dst):
    """Several abnormal regions in one brain scan."""
    t = pd.read_csv(f"{res}/several_tests_off.tsv", sep="\t"); t = t[t.panel == "brain"]; ks = [1, 3, 20]; fig, axs = plt.subplots(1, 3, figsize=(9, 3.1), layout="constrained")
    for ax, (v, ti, top) in zip(axs, (("caught", "(a) Abnormal measures found", 50), ("any_false_flag", "(b) People with any false positive", 25), ("share_of_flags_false", "(c) Flagged measures that are false", 10))):
        if v != "caught": ax.axhline(5, color=INK, lw=1, zorder=1)
        for m in ("Bonferroni", "Borrowed correlations", "Benjamini-Hochberg"):
            r = 100 * t[t.method == m].set_index("tests_pushed").loc[ks, v]; ax.plot(range(3), r, color=M[m][1], marker=M[m][2], lw=1.8, ms=6.5, mec="white", mew=.7)
        ax.set(xticks=range(3), xlim=(-.2, 2.2), ylim=(0, top)); ax.set_xticklabels(ks); title(ax, ti)
    axs[0].set_ylabel("Percent"); axs[1].set_xlabel("Abnormal measures out of 204, each moved by 3 SD"); fig.legend(handles=[mark(m, lw=1.8) for m in ("Bonferroni", "Borrowed correlations", "Benjamini-Hochberg")] + [Line2D([], [], color=INK, lw=1, label="5% target")], loc="outside lower center", ncols=4, frameon=False, fontsize=8); save(fig, dst, "fig5-several-regions")


def fig4(res, dst):
    """When allowing for correlation pays off: panels of 6 measures."""
    t = pd.read_csv(f"{res}/h3_panels.tsv", sep="\t"); fig, ax = plt.subplots(figsize=(5.4, 3.3), layout="constrained"); ax.axhline(0, color=INK, lw=1)
    for k, c, e, l, mk in (("", "#c9c9c9", "white", "Other sets", "o"), ("related", INK, "white", "51 most correlated sets", "o"), ("unrelated", "white", INK, "51 least correlated sets", "s")):
        q = t[t.in_h3.fillna("") == k]; ax.scatter(6 * q.share_of_separate_tests, 100 * q.conformal_minus_bonferroni_39, s=24, facecolor=c, marker=mk, edgecolor=e, linewidth=.6, label=l, zorder=2 + bool(k))
    ax.set(xlabel="Effective number of measures (of 6)", ylabel="Conformal minus Bonferroni,\nsensitivity (percentage points)"); ax.legend(frameon=False, fontsize=8); save(fig, dst, "fig4-correlation")


def figS1(res, dst):
    """Sensitivity by number of local controls."""
    t = pd.read_csv(f"{res}/methods.tsv", sep="\t"); x = [19, 39, 59, 79]; fig, axs = plt.subplots(1, 2, figsize=(8, 3.1), layout="constrained")
    for ax, p, v, ti, lim in zip(axs, ("brain", "blood"), ("caught_3_sd_9_largest", "caught_3_sd"), ("(a) Brain scan, 9 largest sites", "(b) Blood panel"), ((15, 30), (38, 50))):
        for m in ("Bonferroni", "Conformal", "Borrowed correlations"): ax.plot(x, 100 * t[(t.panel == p) & (t.method == m)].set_index("local_people").loc[x, v], color=M[m][1], marker=M[m][2], lw=1.8, ms=6.5, mec="white", mew=.7)
        ax.set(xticks=x, ylim=lim, xlabel="Local controls"); title(ax, ti)
    axs[0].set_ylabel("Sensitivity at 3 SD (%)"); fig.legend(handles=[mark(m, lw=1.8) for m in ("Bonferroni", "Conformal", "Borrowed correlations")], loc="outside lower center", ncols=3, frameon=False, fontsize=8); save(fig, dst, "figS1-local-controls")


if __name__ == "__main__":
    for f in (fig1, fig2, fig3, fig4, fig5, figS1): f(*sys.argv[1:3])
