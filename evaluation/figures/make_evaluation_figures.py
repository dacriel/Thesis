"""Figures for chapter 4 (experimental setup):
  evaluation_overview.pdf  where each evaluation (E1-E5) attaches to the pipeline
  human_evaluation.pdf     design of the human evaluation (E5)
Run from the repo root:  python evaluation/figures/make_evaluation_figures.py
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
os.makedirs(OUT_DIR, exist_ok=True)
plt.rcParams.update({"font.family": "serif", "font.serif": ["DejaVu Serif"]})

STAGE, EVAL, DATA, IO = "#dbe7f3", "#fdf0d5", "#e3f1e3", "#ffffff"
EDGE = "#333333"
DASH = (0, (3, 2))


def new_axes(w, h):
    fig, ax = plt.subplots(figsize=(6.3, 6.3 * h / w))
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    return fig, ax


def box(ax, x, y, w, title, body=None, fill=STAGE, fs=7, bfs=6.2, h=None):
    if h is None:
        h = 0.5 + 0.21 * (body.count("\n") + 1) if body else 0.9
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.1",
                                fc=fill, ec=EDGE, lw=0.9))
    if body:
        ax.text(x, y + h / 2 - 0.14, title, ha="center", va="top", fontsize=fs, fontweight="bold")
        ax.text(x, y + h / 2 - 0.42, body, ha="center", va="top", fontsize=bfs, linespacing=1.35)
    else:
        ax.text(x, y, title, ha="center", va="center", fontsize=fs, fontweight="bold", linespacing=1.3)


def arrow(ax, p, q, dashed=False):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=8, lw=0.8, color=EDGE,
                                 shrinkA=0, shrinkB=1, linestyle=DASH if dashed else "solid"))


def save(fig, name):
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(OUT_DIR, f"{name}.{ext}"), bbox_inches="tight", dpi=200)
    print("written:", os.path.join(OUT_DIR, f"{name}.pdf"))


# ---------------------------------------------------------------------------------------------------
# Evaluation overview: the pipeline as a row of stages, each evaluation attached where it measures.
# ---------------------------------------------------------------------------------------------------
fig, ax = new_axes(10.4, 6.4)
stages = [(0.9, "Literature"), (2.6, "Research\nprogramme"), (4.4, "Experiments\n(agent, judge,\ngate, director)"),
          (6.2, "Thesis\nwriting"), (7.9, "Grading"), (9.55, "Final\nthesis")]
SY, SH = 3.3, 1.0
for i, (x, name) in enumerate(stages):
    w = 1.55 if i == 2 else (1.2 if i == 5 else 1.4)
    box(ax, x, SY, w, name, fill=STAGE if i < 5 else IO, fs=6.4, h=SH)
widths = [1.4, 1.4, 1.55, 1.4, 1.4, 1.2]
for (x1, _), (x2, _), w1, w2 in zip(stages[:-1], stages[1:], widths[:-1], widths[1:]):
    arrow(ax, (x1 + w1 / 2 + 0.02, SY), (x2 - w2 / 2 - 0.02, SY))
ax.text(5.2, SY - 0.78, "one run of the frozen pipeline (architecture-v1.1) per topic, eight topics",
        ha="center", fontsize=6.3, style="italic", color="#444444")

# evaluations above the row
top = [(1.75, "E3  Fault injection", "plant one known fault in a saved\nstage, rerun it: is it caught?",
        [0.9, 2.6, 4.4, 6.2]),
       (5.3, "E2  Gate agreement", "blind LLM label per round\nvs. the gate's decision", [4.4]),
       (8.75, "E4  Process, cost, time", "completion, cost, wall-clock\nfrom the run report", [9.55])]
for x, t, b, targets in top:
    box(ax, x, 5.55, 3.2, t, b, fill=EVAL)
    for tx in targets:
        ax.plot([x, x], [5.0, 4.6], color=EDGE, lw=0.8, ls=DASH) if len(targets) > 1 else None
        if len(targets) > 1:
            ax.plot([min(targets), max(targets)], [4.6, 4.6], color=EDGE, lw=0.8, ls=DASH)
            arrow(ax, (tx, 4.6), (tx, SY + SH / 2), dashed=True)
        else:
            arrow(ax, (x, 5.0), (tx, SY + SH / 2), dashed=True)

# evaluations below the row
bottom = [(3.0, "E1  Grounding audit", "numbers, references and sampled\nclaims traced to their sources", [9.55]),
          (7.2, "E5  Human evaluation", "humans rate six pipeline theses;\ncompared with the grader",
           [7.9, 9.55])]
for x, t, b, _ in bottom:
    box(ax, x, 0.95, 3.35, t, b, fill=EVAL)
ax.plot([3.0, 9.55], [2.05, 2.05], color=EDGE, lw=0.8, ls=DASH)
for x, _, _, _ in bottom:
    ax.plot([x, x], [1.5, 2.05], color=EDGE, lw=0.8, ls=DASH)
arrow(ax, (7.9, 2.05), (7.9, SY - SH / 2), dashed=True)
arrow(ax, (9.55, 2.05), (9.55, SY - SH / 2), dashed=True)
save(fig, "evaluation_overview")

# ---------------------------------------------------------------------------------------------------
# Human evaluation (E5): six pipeline theses -> reading versions -> raters and grader -> comparisons.
# ---------------------------------------------------------------------------------------------------
fig, ax = new_axes(10, 7.4)
theses = [("Bloom filters", "run 1"), ("TSP metaheuristics", "run 2"),
          ("Learned indexes", "run 3"), ("TCP congestion control", "run 4"),
          ("Coverage-guided fuzzing", "run 6"), ("NAS for microcontrollers", "run 8")]
ROW = 0.67
for i, (t, r) in enumerate(theses):
    y = 7.0 - i * ROW
    box(ax, 2.0, y, 3.6, f"{t} ({r})", fill=IO, fs=6, h=0.5)
ax.text(2.0, 7.5, "six pipeline theses", ha="center", fontsize=6.2, style="italic", color="#444444")

box(ax, 6.95, 5.35, 3.2, "Reading versions",
    "same layout for every thesis,\nappendices removed", fill=STAGE)
for i in range(6):
    arrow(ax, (3.82, 7.0 - i * ROW), (5.33, 5.35 + (2.5 - i) * 0.14))

box(ax, 6.95, 3.55, 3.2, "Human raters",
    "recruited by the author;\none thesis each,\none rater per thesis", fill=STAGE)
arrow(ax, (6.95, 4.88), (6.95, 4.13))

box(ax, 6.95, 1.75, 3.2, "Rating form",
    "A  14 rubric criteria of the grader\nB  factual checks, main problem",
    fill=EVAL)
arrow(ax, (6.95, 2.97), (6.95, 2.33))

box(ax, 2.3, 2.6, 4.3, "LLM grader, same text",
    "the pipeline's own grader on the same\nreading versions, no process data, 5 times", fill=STAGE)
box(ax, 2.3, 0.75, 4.3, "Comparisons",
    "grader vs. humans: weighted κ, leniency;\nnamed problems vs. the thesis\nand the run data", fill=DATA)
arrow(ax, (2.3, 2.03), (2.3, 1.38))
arrow(ax, (5.33, 1.75), (4.47, 0.95))
save(fig, "human_evaluation")
