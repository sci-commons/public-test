"""The figures of RESULTS.md, from the tables in the results folder. Run: python3 figures.py RESULTS_FOLDER"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

OUT = Path(sys.argv[1])
INK, SOFT, GRID = "#191919", "#666666", "#e4e4e4"
QUESTIONS, BLOOD, EXAM, BASICS = "#257de0", "#f47230", "#00b894", "#9a9a9a"
plt.rcParams |= {"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT,
                 "ytick.color": INK, "axes.edgecolor": GRID, "svg.hashsalt": "P-0018", "svg.fonttype": "path"}


def table(name):
    return pd.read_csv(OUT / f"{name}.tsv", sep="\t")


def finish(fig, ax_list, name):
    for ax in ax_list:
        for s in ("top", "right", "left"):
            ax.spines[s].set_visible(False)
        ax.tick_params(length=0)
        ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(OUT / name, facecolor="white", metadata={"Date": None})
    plt.close(fig)


# 1: the shopping list at both budgets
d = table("designs")
short = lambda s: "Basics alone" if s == "basics" else "Everything" if s.count("+") == 3 else s.replace("basics + ", "").replace("blood", "blood tests").capitalize()
order = d[d.budget == 1_000_000].sort_values("share_explained").design.tolist()
fig, axes = plt.subplots(1, 2, figsize=(8.2, 4.3), sharey=True)
for ax, b in zip(axes, (100_000, 1_000_000)):
    g = d[d.budget == b].set_index("design").loc[order]
    v = 100 * g.share_explained
    for i, (x, n) in enumerate(zip(v, g.people)):
        ax.barh(i, x, height=.62, color=QUESTIONS if "questions" in order[i] else BASICS)
        ax.text(x + .5, i, f"{x:.1f}%", va="center", fontweight="bold" if x == v.max() else "normal")
        ax.text(.5, i, f"{n:,} people", va="center", color="white", fontsize=9)
    ax.set_title(f"${b:,}", loc="left", fontweight="bold", fontsize=12.5)
    ax.set_xlim(0, 30)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
axes[0].set_yticks(range(8), [short(s) for s in order])
finish(fig, axes, "figure-1.svg")

# 2: the three predictions
t = table("tests")
rows = [(0, "H1", "Questions, over an exam"), (1, "H1", "Questions, over blood tests"), (2, "H2", "Questions, over more people"),
        (3, "H3", "Questions + blood tests, over questions"), (4, "H3", "Questions + blood tests, over questions + exam")]
heads = {0: "H1. Ask first, $1,000,000", 2: "H2. Questions in a small study, $100,000", 3: "H3. Add blood tests next, $1,000,000"}
fig, ax = plt.subplots(figsize=(8.2, 4.4))
y, ticks = 0, []
for i, h, label in rows:
    if i in heads:
        y -= 1 if i else 0
        ax.text(-.02, y, heads[i], transform=ax.get_yaxis_transform(), ha="right", va="center", fontweight="bold")
        y -= 1
    r = 100 * t.loc[i, ["difference", "low", "high"]].astype(float)
    sure = r.low > 0 or r.high < 0
    ax.plot([r.low, r.high], [y, y], color=QUESTIONS if sure else BASICS, lw=3, solid_capstyle="round")
    ax.scatter(r.difference, y, s=95, color=QUESTIONS if sure else BASICS, edgecolor="white", linewidth=1.5, zorder=3)
    ax.text(9.6, y, f"{r.difference:.1f}", ha="right", va="center")
    ticks.append((y, label))
    y -= 1
ax.axvline(0, color=INK, lw=1.2)
ax.set_yticks([p for p, _ in ticks], [s for _, s in ticks])
ax.set_xlim(-2.4, 9.8)
ax.set_ylim(y + .4, .7)
ax.set_xticks(range(-2, 9, 2))
ax.grid(axis="x", color=GRID, lw=.8)
ax.set_xlabel("Gain in the share explained, in percentage points")
finish(fig, [ax], "figure-2.svg")

# 3: what each kind of data gains by budget
b = table("by_budget")
b[["what", "budget"]] = b.comparison.str.extract(r"^(.*), \$([\d,]+)$")
b["budget"] = b.budget.str.replace(",", "").astype(int)
fig, axes = plt.subplots(1, 2, figsize=(8.2, 3.9), sharey=True)
panels = (("Added to the basics", [("questions or basics", QUESTIONS, "Questions"), ("blood or basics", BLOOD, "Blood tests"), ("exam or basics", EXAM, "Exam")]),
          ("Added to the questions", [("questions and blood, or questions", BLOOD, "Blood tests"), ("questions and exam, or questions", EXAM, "Exam")]))
places = sorted(b.budget.unique())
for ax, (title, lines) in zip(axes, panels):
    for k, (what, color, name) in enumerate(lines):
        g = b[b.what == what].sort_values("budget")
        x = [places.index(p) + .14 * (k - (len(lines) - 1) / 2) for p in g.budget]
        ax.plot(x, 100 * g.difference, color=color, lw=2, marker="o", ms=7, mec="white", mew=1.2, label=name, zorder=3)
        ax.vlines(x, 100 * g.low, 100 * g.high, color=color, lw=2, alpha=.45)
    ax.axhline(0, color=INK, lw=1.2)
    ax.set_title(title, loc="left", fontweight="bold", fontsize=12)
    ax.set_xticks(range(len(places)), [f"${p // 1000}k" if p < 1_000_000 else "$1M" for p in places])
    ax.grid(axis="y", color=GRID, lw=.8)
    ax.legend(frameon=False, loc="upper left", handletextpad=.4)
    ax.set_xlabel("Budget")
axes[0].set_ylabel("Gain in the share explained,\nin percentage points")
finish(fig, axes, "figure-3.svg")
