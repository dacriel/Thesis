"""Figure 3.2: the decision rule of the quality gate (interpretation/interpret_results.py, quality_gate()).
Run from the repo root:  python evaluation/figures/make_gate_figure.py
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
os.makedirs(OUT_DIR, exist_ok=True)
plt.rcParams.update({"font.family": "serif", "font.serif": ["DejaVu Serif"]})

Q, PASS, FAIL, PRE = "#f4f4f4", "#e3f1e3", "#f6e0dc", "#dbe7f3"
EDGE = "#333333"

W, H = 10, 9.4
fig, ax = plt.subplots(figsize=(6.3, 6.3 * H / W))
ax.set_xlim(0, W)
ax.set_ylim(0, H)
ax.axis("off")


def box(x, y, w, h, text, fill, fs=6.8, bold=False):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc=fill, ec=EDGE, lw=0.9))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, linespacing=1.35,
            fontweight="bold" if bold else "normal")


def arrow(p, q, label=None):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=9, lw=0.9, color=EDGE,
                                 shrinkA=0, shrinkB=1))
    if label:
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        ax.text(mx + 0.12, my + (0.12 if p[1] == q[1] else 0), label, ha="left", va="center", fontsize=6.4,
                style="italic", color="#444444")


QX, QW, QH = 3.6, 5.0, 0.8
FX, FW = 8.3, 2.4

box(4.9, 8.85, 9.4, 0.85,
    "Before the gate: the measurement is marked invalid if the judge says so, if a sanity check\n"
    "in output.json failed, or if the convergence check finds too many runs stopped at the epoch cap.\n"
    "An invalid measurement turns a conclusive verdict into “inconclusive”.", PRE, fs=6.3)
arrow((QX, 8.42), (QX, 7.95))

steps = [
    (7.55, "Is the verdict conclusive\n(confirmed, partially confirmed or rejected)?", "no"),
    (6.25, "Is the fidelity to the specification “full”\n(every step implemented, nothing undeclared)?", None),
    (4.95, "Is the fidelity at least “partial”\n(at least half of the steps implemented)?", "no"),
    (3.65, "Is the measurement valid and\nis no step missing?", "no"),
    (2.35, "Did the judge mark every gap as\nnot affecting the conclusion?", "no"),
]
for y, text, _ in steps:
    box(QX, y, QW, QH, text, Q)
for (y1, _, _), (y2, _, _) in zip(steps[:-1], steps[1:]):
    arrow((QX, y1 - QH / 2), (QX, y2 + QH / 2), "no" if y1 == 6.25 else "yes")

for y, _, lab in steps:
    if lab:
        box(FX, y, FW, 0.6, "fail → next round", FAIL)
        arrow((QX + QW / 2, y), (FX - FW / 2, y), "no")

box(FX, 6.25, FW, 0.6, "pass", PASS, bold=True)
arrow((QX + QW / 2, 6.25), (FX - FW / 2, 6.25), "yes")

box(QX, 0.95, QW + 0.6, 0.8, "pass with minor deviations\n(reported as limitations in the Method chapter)",
    PASS, bold=True)
arrow((QX, 2.35 - QH / 2), (QX, 0.95 + 0.4), "yes")

for ext in ("pdf", "png"):
    fig.savefig(os.path.join(OUT_DIR, f"quality_gate.{ext}"), bbox_inches="tight", dpi=200)
print("written:", os.path.join(OUT_DIR, "quality_gate.pdf"))
