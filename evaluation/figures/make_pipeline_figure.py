"""Figure 3.1: architecture of the pipeline (frozen version architecture-v1.1). Draws pipeline_overview.pdf
(for LaTeX) and a .png preview. Run from the repo root:  python evaluation/figures/make_pipeline_figure.py
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
os.makedirs(OUT_DIR, exist_ok=True)
plt.rcParams.update({"font.family": "serif", "font.serif": ["DejaVu Serif"]})

# Greyscale-friendly fills: main stages, per-experiment stages, support components, input/output.
MAIN, EXP, SUPPORT, IO = "#dbe7f3", "#e3f1e3", "#f4f4f4", "#ffffff"
EDGE = "#333333"
TITLE_FS, BODY_FS, NOTE_FS = 9, 7.6, 7.4

W, H = 10, 12.15
fig, ax = plt.subplots(figsize=(6.3, 6.3 * H / W))
ax.set_xlim(0, W)
ax.set_ylim(0, H)
ax.axis("off")

BH = 0.86                   # height of a stage box
MX, MW = 3.4, 5.0           # main column: centre and width (x from 0.9 to 5.9)
SX, SW = 8.0, 2.6           # side column: centre and width (x from 6.7 to 9.3)
ML, MR, SL, SR = MX - MW / 2, MX + MW / 2, SX - SW / 2, SX + SW / 2


def box(x, y, w, title, body=None, fill=MAIN, h=BH):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc=fill, ec=EDGE, lw=0.9))
    ax.text(x, y + (0.17 if body else 0), title, ha="center", va="center", fontsize=TITLE_FS, fontweight="bold")
    if body:
        ax.text(x, y - 0.19, body, ha="center", va="center", fontsize=BODY_FS)


def line(points):
    """Polyline through the given points, with an arrowhead on the last segment."""
    for p, q in zip(points[:-2], points[1:-1]):
        ax.plot([p[0], q[0]], [p[1], q[1]], color=EDGE, lw=0.9, solid_capstyle="round")
    ax.add_patch(FancyArrowPatch(points[-2], points[-1], arrowstyle="-|>", mutation_scale=9, lw=0.9,
                                 color=EDGE, shrinkA=0, shrinkB=1))


def down(y1, y2, h1=BH, h2=BH):
    line([(MX, y1 - h1 / 2 - 0.02), (MX, y2 + h2 / 2 + 0.02)])


def note(x, y, text, ha="left", **kw):
    ax.text(x, y, text, ha=ha, va="center", fontsize=NOTE_FS, style="italic", color="#444444", **kw)


Y_IN, Y_LIT, Y_PROG = 11.85, 10.8, 9.55
Y_DES, Y_AG, Y_JU, Y_DIR = 7.85, 6.35, 5.1, 3.5
Y_WR, Y_GR, Y_OUT = 2.1, 0.85, -0.2

# --- before the experiments ------------------------------------------------------------------------
box(MX, Y_IN, MW, "Input: research topic", fill=IO, h=0.5)
down(Y_IN, Y_LIT, h1=0.5)
box(MX, Y_LIT, MW, "Literature review", "verified papers and evidence table")
down(Y_LIT, Y_PROG)
box(MX, Y_PROG, MW, "Research programme", "main question and three hypotheses")
down(Y_PROG, Y_DES)

# --- per experiment (dashed container) ---------------------------------------------------------------
ax.add_patch(FancyBboxPatch((0.2, Y_DIR - 0.63), 9.6, Y_DES - Y_DIR + 1.63,
                            boxstyle="round,pad=0.02,rounding_size=0.15", fc="none", ec="#777777", lw=0.9,
                            ls=(0, (4, 3))))
note(9.6, Y_DES + 0.72, "for each experiment (at most 3)", ha="right")

box(MX, Y_DES, MW, "Experiment design", "steps, metrics and decision rule", fill=EXP)
box(SX, Y_DES, SW, "Validation", "nine criteria", fill=SUPPORT)
line([(MR + 0.02, Y_DES + 0.13), (SL - 0.02, Y_DES + 0.13)])
line([(SL - 0.02, Y_DES - 0.13), (MR + 0.02, Y_DES - 0.13)])
down(Y_DES, Y_AG)

box(MX, Y_AG, MW, "Execution agent", "writes and runs the code", fill=EXP)
box(SX, Y_AG, SW, "Docker sandbox", "2 CPU, 2 GB, no GPU", fill=SUPPORT)
line([(MR + 0.02, Y_AG + 0.13), (SL - 0.02, Y_AG + 0.13)])
line([(SL - 0.02, Y_AG - 0.13), (MR + 0.02, Y_AG - 0.13)])
down(Y_AG, Y_JU)

box(MX, Y_JU, MW, "Judge", "fidelity, validity and verdict", fill=EXP)
box(SX, Y_JU, SW, "Quality gate", "fixed rule in code", fill=SUPPORT)
line([(MR + 0.02, Y_JU), (SL - 0.02, Y_JU)])

# fail -> back to the agent (around the right side)
y_top = (Y_DES + Y_AG) / 2 - 0.08
line([(SR + 0.02, Y_JU), (9.55, Y_JU), (9.55, y_top), (MR - 0.5, y_top), (MR - 0.5, Y_AG + BH / 2 + 0.02)])
note(SX, y_top + 0.17, "fail: retry with feedback", ha="center")

# pass (or best round) -> research director
y_mid = (Y_JU + Y_DIR) / 2 - 0.12
line([(SX, Y_JU - BH / 2 - 0.02), (SX, y_mid), (MX, y_mid), (MX, Y_DIR + BH / 2 + 0.02)])
note(SX - 0.1, y_mid + 0.17, "pass, or best round", ha="right")
box(MX, Y_DIR, MW, "Research director", "continue, adapt, redesign or stop")

# loop back to the next design (left side)
line([(ML - 0.02, Y_DIR), (0.55, Y_DIR), (0.55, Y_DES), (ML - 0.02, Y_DES)])
note(0.38, (Y_DIR + Y_DES) / 2, "next experiment", ha="center", rotation=90)

# --- after the experiments ---------------------------------------------------------------------------
down(Y_DIR, Y_WR)
box(MX, Y_WR, MW, "Thesis writing", "fact sheets, section plans and checks")
down(Y_WR, Y_GR)
box(MX, Y_GR, MW, "Grading", "UGent rubric, 16 criteria")
down(Y_GR, Y_OUT, h2=0.5)
box(MX, Y_OUT, MW, "Output: thesis and grading report", fill=IO, h=0.5)
ax.set_ylim(-0.5, H)

for ext in ("pdf", "png"):
    fig.savefig(os.path.join(OUT_DIR, f"pipeline_overview.{ext}"), bbox_inches="tight", dpi=200)
print("written:", os.path.join(OUT_DIR, "pipeline_overview.pdf"))
