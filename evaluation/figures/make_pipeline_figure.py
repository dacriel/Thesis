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
TITLE_FS, BODY_FS, NOTE_FS = 8, 6.5, 6.4

W, H = 10, 15.6
fig, ax = plt.subplots(figsize=(6.3, 6.3 * H / W))
ax.set_xlim(0, W)
ax.set_ylim(0, H)
ax.axis("off")


def box(x, y, w, h, title, body=None, fill=MAIN, title_fs=TITLE_FS):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc=fill, ec=EDGE, lw=0.9))
    if body:
        ax.text(x, y + h / 2 - 0.2, title, ha="center", va="top", fontsize=title_fs, fontweight="bold")
        ax.text(x, y + h / 2 - 0.55, body, ha="center", va="top", fontsize=BODY_FS, linespacing=1.4)
    else:
        ax.text(x, y, title, ha="center", va="center", fontsize=title_fs, fontweight="bold")


def line(points):
    """Polyline through the given points, with an arrowhead on the last segment."""
    for p, q in zip(points[:-2], points[1:-1]):
        ax.plot([p[0], q[0]], [p[1], q[1]], color=EDGE, lw=0.9, solid_capstyle="round")
    ax.add_patch(FancyArrowPatch(points[-2], points[-1], arrowstyle="-|>", mutation_scale=9, lw=0.9,
                                 color=EDGE, shrinkA=0, shrinkB=1))


def note(x, y, text, ha="left", color="#444444", weight="normal", style="italic", fs=NOTE_FS):
    ax.text(x, y, text, ha=ha, va="center", fontsize=fs, style=style, color=color, linespacing=1.3,
            fontweight=weight)


MX, MW = 3.4, 5.6           # main column: centre and width (x from 0.6 to 6.2)
SX, SW = 8.15, 2.6          # side column: centre and width (x from 6.85 to 9.45)
L, R = MX + MW / 2, SX - SW / 2  # inner edges of the gap between the columns

# --- input ---------------------------------------------------------------------------------------
box(MX, 15.05, 4.6, 0.55, "Input: research topic (one string)", fill=IO)
line([(MX, 14.77), (MX, 14.35)])

# --- literature review ---------------------------------------------------------------------------
box(MX, 13.55, MW, 1.6, "Literature review",
    "outline + seminal works, verified in OpenAlex\n"
    "→ arXiv + OpenAlex search, relevance score 1–5\n"
    "→ extraction, quotes + figures checked against the PDF\n"
    "→ chapter + evidence table")
note(6.4, 13.55, "not blocking: if it fails,\nthe run continues\nwithout literature")
line([(MX, 12.75), (MX, 12.35)])

# --- research programme --------------------------------------------------------------------------
box(MX, 11.9, MW, 0.9, "Research programme", "one overarching question, 3 planned sub-hypotheses")
note(6.4, 11.9, "blocking: no hypothesis\n→ the run stops")
line([(MX, 11.45), (MX, 10.72)])

# --- per experiment (dashed container) -----------------------------------------------------------
ax.add_patch(FancyBboxPatch((0.25, 3.95), 9.5, 7.2, boxstyle="round,pad=0.02,rounding_size=0.15",
                            fc="none", ec="#777777", lw=0.9, ls=(0, (4, 3))))
note(3.6, 10.95, "for each experiment, one at a time (at most 3)", fs=6.8)

# design <-> validation
box(MX, 10.15, MW, 1.1, "Experiment design",
    "specification: steps, metrics, seeds,\ndecision rule, dataset choice", fill=EXP)
box(SX, 10.15, SW, 1.1, "Validation", "9 criteria\n(4 core + 5 quality)", fill=SUPPORT)
line([(L, 10.28), (R, 10.28)])
line([(R, 10.02), (L, 10.02)])
note((L + R) / 2, 9.75, "revise\n≤ 2×", ha="center", fs=6)

line([(MX, 9.6), (MX, 8.85)])
note(MX + 0.12, 9.3, "approved")

# agent <-> sandbox
box(MX, 8.1, MW, 1.45, "Execution agent (gpt-5.3-codex)",
    "tools: run_python · submit_final · check_job · kill_job\n"
    "no time limit, monitors its own runs; checks every\n"
    "step of the specification after a successful final run", fill=EXP)
box(SX, 8.1, SW, 1.4, "Docker sandbox", "2 CPU · 2 GB · no GPU\nwrites output.json\n+ plot.png", fill=SUPPORT)
line([(L, 8.27), (R, 8.27)])
line([(R, 7.93), (L, 7.93)])
note((L + R) / 2, 8.47, "code", ha="center", fs=6)
note((L + R) / 2, 7.73, "result", ha="center", fs=6)

# judge -> gate
line([(MX, 7.375), (MX, 6.95)])
box(MX, 6.4, MW, 1.1, "Judge (gpt-5.3-codex)",
    "step checklist with evidence · undeclared deviations\n"
    "measurement validity · hypothesis verdict", fill=EXP)
box(SX, 6.25, SW, 1.7, "Quality gate",
    "deterministic rule\n(Figure 3.2), never\nlooks at whether the\nhypothesis held", fill=SUPPORT)
line([(L, 6.4), (R, 6.4)])

# fail -> back to the agent (around the right side)
line([(SX + SW / 2, 6.6), (9.62, 6.6), (9.62, 9.15), (L - 0.4, 9.15), (L - 0.4, 8.85)])
note(7.95, 9.36, "fail → retry with feedback (≤ 2 extra rounds)", ha="center", fs=6)

# pass (or best round) -> research director
line([(SX, 5.4), (SX, 5.25), (MX, 5.25), (MX, 5.07)])
note(MX + 0.12, 5.42, "pass, or the best round")
box(MX, 4.6, MW, 0.9, "Research director", "stop · next planned · adapted · redesign")

# loop back to the next design (left side)
line([(0.6, 4.6), (0.42, 4.6), (0.42, 10.15), (0.6, 10.15)])
ax.text(0.33, 7.3, "next experiment", rotation=90, ha="center", va="center", fontsize=6, style="italic",
        color="#444444")

line([(MX, 4.15), (MX, 3.57)])
note(MX + 0.12, 3.8, "stop, or 3 experiments done")

# --- thesis writing, grading, output ---------------------------------------------------------------
box(MX, 2.95, MW, 1.2, "Thesis writing",
    "fact sheet per experiment → fixed section plans\n"
    "→ deterministic + LLM checks, ≤ 2 repairs per section")
line([(MX, 2.35), (MX, 1.97)])
box(MX, 1.4, MW, 1.1, "Grading",
    "official UGent rubric: 16 applicable criteria,\ntwo passes, no total score")
line([(MX, 0.85), (MX, 0.57)])
box(MX, 0.275, MW, 0.55, "Output: thesis + LaTeX project + grading report", fill=IO, title_fs=7)
note(6.4, 1.6, "every stage is timed,\nfailures are caught,\ncheckpoint for --resume")

for ext in ("pdf", "png"):
    fig.savefig(os.path.join(OUT_DIR, f"pipeline_overview.{ext}"), bbox_inches="tight", dpi=200)
print("written:", os.path.join(OUT_DIR, "pipeline_overview.pdf"))
