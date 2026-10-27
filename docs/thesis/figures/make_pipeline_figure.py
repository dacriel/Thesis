"""Figure 3.1: architecture of the pipeline. Draws pipeline_overview.pdf (for LaTeX) and a .png
preview. Run from the repo root:  python docs/thesis/figures/make_pipeline_figure.py
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.family": "serif", "font.serif": ["DejaVu Serif"]})

# Greyscale-friendly fills: main stages, per-experiment stages, support components, input/output.
MAIN, EXP, SUPPORT, IO = "#dbe7f3", "#e3f1e3", "#f4f4f4", "#ffffff"
EDGE = "#333333"
TITLE_FS, BODY_FS, NOTE_FS = 8, 6.5, 6.4

W, H = 10, 14.6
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
box(MX, 14.05, 4.6, 0.55, "Input: research topic (one string)", fill=IO)
line([(MX, 13.77), (MX, 13.35)])

# --- literature review ---------------------------------------------------------------------------
box(MX, 12.625, MW, 1.45, "Literature review",
    "outline (4–6 subtopics) → arXiv search per subtopic\n"
    "→ full-text extraction + separate hallucination check\n"
    "→ publication status (OpenAlex) → chapter in two passes")
note(6.4, 12.625, "not blocking: if it fails,\nthe run continues\nwithout literature")
line([(MX, 11.9), (MX, 11.45)])

# --- research programme --------------------------------------------------------------------------
box(MX, 11.025, MW, 0.85, "Research programme", "one overarching question, 1–3 related sub-hypotheses")
note(6.4, 11.025, "blocking: no hypothesis\n→ the run stops")
line([(MX, 10.6), (MX, 9.9)])

# --- per sub-hypothesis (dashed container) --------------------------------------------------------
ax.add_patch(FancyBboxPatch((0.25, 4.0), 9.5, 6.35, boxstyle="round,pad=0.02,rounding_size=0.15",
                            fc="none", ec="#777777", lw=0.9, ls=(0, (4, 3))))
note(3.6, 10.13, "for each sub-hypothesis (a failed one does not stop the others)", fs=6.8)

# design <-> validation
box(MX, 9.325, MW, 1.15, "Experiment design",
    "specification: steps, metrics, seeds,\ndecision rule, dataset choice", fill=EXP)
box(SX, 9.325, SW, 1.15, "Validation", "9 criteria\n(4 core + 5 quality)", fill=SUPPORT)
line([(L, 9.45), (R, 9.45)])
line([(R, 9.2), (L, 9.2)])
note((L + R) / 2, 8.93, "revise\n≤ 2×", ha="center", fs=6)

# quality loop
line([(MX, 8.75), (MX, 7.9)])
note(MX + 0.12, 8.45, "approved")
note(3.25, 8.3, "quality loop\n(≤ 2 extra rounds)", ha="right", color="#2f5f2f", weight="bold", style="normal",
     fs=6.8)

# agent <-> sandbox
box(MX, 7.175, MW, 1.45, "Execution agent (gpt-5.3-codex)",
    "tools: run_python · submit_final · check_job · kill_job\n"
    "no time limit, monitors its own runs; checks every\n"
    "step of the specification after a successful final run", fill=EXP)
box(SX, 7.175, SW, 1.4, "Docker sandbox", "2 CPU · 2 GB · no GPU\nwrites output.json\n+ plot.png", fill=SUPPORT)
line([(L, 7.35), (R, 7.35)])
line([(R, 7.0), (L, 7.0)])
note((L + R) / 2, 7.55, "code", ha="center", fs=6)
note((L + R) / 2, 6.8, "result", ha="center", fs=6)

# judge -> gate
line([(MX, 6.45), (MX, 6.0)])
box(MX, 5.45, MW, 1.1, "Judge (gpt-5.3-codex)",
    "step checklist with evidence · undeclared deviations\n"
    "measurement validity · hypothesis verdict", fill=EXP)
box(SX, 5.4, SW, 1.6, "Quality gate",
    "fidelity = full and\nverdict ≠ inconclusive\n(never: is the\nhypothesis confirmed?)", fill=SUPPORT)
line([(L, 5.45), (R, 5.45)])

# fail -> back to the agent (around the right side)
line([(SX + SW / 2, 5.65), (9.62, 5.65), (9.62, 8.2), (L - 0.4, 8.2), (L - 0.4, 7.9)])
note(SX, 8.38, "fail → retry with feedback", ha="center")

# pass (or best round) -> out of the container
line([(SX, 4.6), (SX, 4.4), (MX, 4.4), (MX, 3.65)])
note(MX + 0.12, 4.22, "pass, or the best round after the last retry")

# --- thesis writing, grading, output ---------------------------------------------------------------
box(MX, 3.075, MW, 1.15, "Thesis writing",
    "chapters 1–7, abstracts, appendices (code + raw output),\nLaTeX project on the UGent template")
line([(MX, 2.5), (MX, 2.1)])
box(MX, 1.525, MW, 1.15, "Grading",
    "official UGent rubric: 16 applicable criteria,\ntwo passes, no total score")
line([(MX, 0.95), (MX, 0.6)])
box(MX, 0.325, MW, 0.55, "Output: thesis + LaTeX project + grading report", fill=IO, title_fs=7)
note(6.4, 1.2, "every stage is timed,\nfailures are caught,\ncheckpoint for --resume")

for ext in ("pdf", "png"):
    fig.savefig(os.path.join(OUT_DIR, f"pipeline_overview.{ext}"), bbox_inches="tight", dpi=200)
print("written:", os.path.join(OUT_DIR, "pipeline_overview.pdf"))
