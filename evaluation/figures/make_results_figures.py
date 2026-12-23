"""Figures for chapter 5 (results), from evaluation/results_analysis/output/process_data.json and the other
evaluation outputs. Run from the repo root:  python evaluation/figures/make_results_figures.py

Colours: the validated reference palette of the data-viz method (categorical slots in fixed order; a single
blue ramp for ordered levels). Every figure also has the numbers in a table or in the text of chapter 5.
"""
import glob
import json
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Patch  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
os.makedirs(OUT_DIR, exist_ok=True)
DATA = os.path.join(ROOT, "evaluation", "results_analysis", "output", "process_data.json")

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["DejaVu Serif"], "font.size": 8,
    "axes.edgecolor": "#9c9c9c", "axes.linewidth": 0.6, "axes.labelcolor": "#191919",
    "xtick.color": "#666666", "ytick.color": "#666666", "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False,
})
TEXT, MUTED, GRID, SURFACE = "#191919", "#666666", "#e6e6e6", "#ffffff"
CAT = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
RAMP = ["#84b9f3", "#338ced", "#1b64be", "#0e3d7e"]           # ordinal: low -> high
GRAY = "#bdbdbd"

GROUPS = ["Literature", "Programme and design", "Agent (execution)", "Judge and director", "Writing", "Grading"]
VERDICTS = [("bevestigd", "Confirmed"), ("gedeeltelijk_bevestigd", "Partially confirmed"),
            ("verworpen", "Rejected"), ("niet_conclusief", "Inconclusive"), (None, "No result")]
VERDICT_COLOR = {"bevestigd": CAT[0], "gedeeltelijk_bevestigd": CAT[2], "verworpen": CAT[1],
                 "niet_conclusief": CAT[3], None: GRAY}
LEVELS = ["Insufficient or Weak", "Sufficient", "Good or Very Good", "Excellent"]
CRITERIA = [
    ("research", "Research"), ("critical_processing", "Processing and critical analysis"),
    ("problem_insight", "Insight into the problem"), ("research_question", "Research question"),
    ("organizational_skills", "Organisational skills"), ("methodology_quality", "Quality of the methodology"),
    ("applying_knowledge", "Applying knowledge"), ("implementation", "Implementation"),
    ("conceptual_thinking", "Conceptual thinking"), ("dealing_with_uncertainty", "Dealing with uncertainty"),
    ("justifying_choices", "Justifying choices"), ("critical_analysis", "Critical analysis"),
    ("clear_communication", "Clear communication"), ("reflection", "Reflection"),
    ("scientific_integrity", "Scientific integrity"), ("ethical_conduct", "Ethical conduct"),
]


def save(fig, name):
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(OUT_DIR, f"{name}.{ext}"), bbox_inches="tight", dpi=200)
    plt.close(fig)
    print("written:", os.path.join(OUT_DIR, f"{name}.pdf"))


def run_labels(runs):
    return [f"{r['run']}  {r['short']}" for r in runs]


# -------------------------------------------------------------------------------------------- cost and time
def fig_cost_time(runs):
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 3.0), sharey=True, gridspec_kw={"wspace": 0.08})
    y = list(range(len(runs)))[::-1]
    for ax, key, unit, scale in ((axes[0], "cost_usd_by_group", "Cost (EUR)", 0.86),
                                 (axes[1], "hours_by_group", "Wall-clock time of the stages (h)", 1.0)):
        left = [0.0] * len(runs)
        for g, color in zip(GROUPS, CAT):
            vals = [(r[key].get(g) or 0) * scale for r in runs]
            ax.barh(y, vals, left=left, height=0.62, color=color, edgecolor=SURFACE, linewidth=1.0, label=g)
            left = [a + b for a, b in zip(left, vals)]
        for yy, total in zip(y, left):
            ax.text(total + max(left) * 0.015, yy, f"{total:.1f}", va="center", fontsize=6.5, color=TEXT)
        ax.set_xlabel(unit)
        ax.xaxis.grid(True, color=GRID, linewidth=0.5)
        ax.set_axisbelow(True)
        ax.set_xlim(0, max(left) * 1.13)
    axes[0].set_yticks(y)
    axes[0].set_yticklabels(run_labels(runs))
    axes[1].tick_params(left=False)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.2),
               fontsize=7)
    save(fig, "res_cost_time")


# -------------------------------------------------------------------------------------------- literature
def fig_literature(runs):
    fig, axes = plt.subplots(1, 3, figsize=(6.3, 2.5), sharey=True, gridspec_kw={"wspace": 0.12})
    y = list(range(len(runs)))[::-1]
    lit = [r["literature"] for r in runs]

    def stacked(ax, parts, title):
        left = [0] * len(runs)
        for label, vals, color in parts:
            ax.barh(y, vals, left=left, height=0.62, color=color, edgecolor=SURFACE, linewidth=1.0, label=label)
            left = [a + b for a, b in zip(left, vals)]
        ax.set_title(title, fontsize=7.5, color=TEXT, loc="left")
        ax.xaxis.grid(True, color=GRID, linewidth=0.5)
        ax.set_axisbelow(True)
        ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), fontsize=6.3, ncol=1)

    kept = [l["n_papers"] for l in lit]
    stacked(axes[0], [("Kept in the evidence table", kept, CAT[0]),
                      ("Scored, not kept", [l["n_candidates_scored"] - k for l, k in zip(lit, kept)], GRAY)],
            "Candidate papers")
    stacked(axes[1], [("Kept (found in the PDF)", [l["quotes_kept"] for l in lit], CAT[0]),
                      ("Removed by the check", [l["quotes_removed"] for l in lit], CAT[1])],
            "Quotes from the papers")
    stacked(axes[2], [("Verified in OpenAlex", [l["seminal_verified"] for l in lit], CAT[0]),
                      ("Not found, dropped", [l["seminal_not_found"] for l in lit], CAT[1]),
                      ("Other (mismatch, in review)",
                       [l["seminal_proposed"] - l["seminal_verified"] - l["seminal_not_found"] for l in lit], GRAY)],
            "Proposed seminal works")
    axes[0].set_yticks(y)
    axes[0].set_yticklabels(run_labels(runs))
    for ax in axes[1:]:
        ax.tick_params(left=False)
    save(fig, "res_literature")


# -------------------------------------------------------------------------------------------- quality loop
def fig_quality_loop(runs):
    rows = [(r["run"], e) for r in runs for e in r["experiments"]]
    fig, ax = plt.subplots(figsize=(6.3, 4.6))
    ylabels = []
    for k, (run, e) in enumerate(rows):
        y = len(rows) - 1 - k
        ylabels.append(f"Run {run}, exp. {e['index']}")
        rounds = e["rounds"]
        kept = kept_round(e)
        ax.plot([0, len(rounds) - 1], [y, y], color=GRID, linewidth=1.2, zorder=1)
        for rr in rounds:
            v = rr.get("verdict") if rr.get("success") else None
            color = VERDICT_COLOR.get(v, GRAY)
            passed = rr.get("gate_passed")
            ax.scatter(rr["round"], y, s=70, marker="o", facecolor=color if passed else SURFACE,
                       edgecolor=color, linewidth=1.6, zorder=3)
            if rr["round"] == kept:
                ax.scatter(rr["round"], y, s=190, marker="o", facecolor="none", edgecolor=TEXT, linewidth=0.8,
                           zorder=2)
        ax.text(2.45, y, f"{sum(x['duration_h'] for x in rounds):.1f} h", va="center", fontsize=6.3, color=MUTED)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels(ylabels[::-1], fontsize=6.5)
    ax.set_xticks([0, 1, 2])
    ax.set_xticklabels(["First execution", "Extra round 1", "Extra round 2"])
    ax.set_xlim(-0.4, 2.8)
    ax.set_ylim(-0.7, len(rows) - 0.3)
    for b in range(1, 8):
        yb = len(rows) - 1 - 3 * b + 0.5
        ax.axhline(yb, color=GRID, linewidth=0.5, zorder=0)
    ax.spines["left"].set_visible(False)
    ax.tick_params(left=False)
    handles = [Line2D([], [], marker="o", linestyle="", markerfacecolor=VERDICT_COLOR[v], markeredgecolor=VERDICT_COLOR[v],
                      markersize=6, label=lab) for v, lab in VERDICTS]
    handles += [Line2D([], [], marker="o", linestyle="", markerfacecolor=SURFACE, markeredgecolor=MUTED,
                       markersize=6, label="Gate not passed (open)"),
                Line2D([], [], marker="o", linestyle="", markerfacecolor=MUTED, markeredgecolor=MUTED,
                       markersize=6, label="Gate passed (filled)"),
                Line2D([], [], marker="o", linestyle="", markerfacecolor="none", markeredgecolor=TEXT,
                       markersize=10, label="Round kept for the thesis")]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.45, -0.07), ncol=3, fontsize=6.5)
    ax.text(2.45, len(rows) - 0.2, "time", fontsize=6.3, color=MUTED, va="bottom")
    save(fig, "res_quality_loop")


def kept_round(e):
    fid = {"volledig": 3, "gedeeltelijk": 2, "sterk_vereenvoudigd": 1}
    rounds = e["rounds"]
    passed = [r for r in rounds if r.get("gate_passed")]
    if passed:
        return passed[0]["round"]
    best, best_rank = None, None
    for r in rounds:
        rank = (0, 0, 0) if not r.get("success") else (1, fid.get(r.get("fidelity"), 0),
                                                        int(r.get("verdict") != "niet_conclusief"))
        if best_rank is None or rank > best_rank:
            best, best_rank = r["round"], rank
    return best


# -------------------------------------------------------------------------------------------- writing checks
def fig_writing(runs, categories):
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.6), gridspec_kw={"width_ratios": [1.15, 1], "wspace": 1.05})
    ax = axes[0]
    y = list(range(len(runs)))[::-1]
    before = [r["writing_checks"]["sections_with_problems_before_repair"] for r in runs]
    after = [len(r["writing_checks"].get("sections_with_remaining_problems") or []) for r in runs]
    total = [r["writing_checks"]["sections"] for r in runs]
    ax.barh([v + 0.17 for v in y], before, height=0.32, color=CAT[1], edgecolor=SURFACE, label="Problems in the first draft")
    ax.barh([v - 0.17 for v in y], after, height=0.32, color=CAT[0], edgecolor=SURFACE, label="Problems left after repair")
    ax.axvline(total[0], color=MUTED, linewidth=0.6, linestyle=(0, (3, 2)))
    ax.text(total[0] - 0.5, -0.9, f"all {total[0]}", fontsize=6.3, color=MUTED, ha="right")
    ax.set_yticks(y)
    ax.set_yticklabels(run_labels(runs), fontsize=6.8)
    ax.set_xlabel("Sections (of 38 per thesis)")
    ax.xaxis.grid(True, color=GRID, linewidth=0.5)
    ax.set_axisbelow(True)
    ax.legend(loc="upper center", bbox_to_anchor=(0.4, -0.2), fontsize=6.5, ncol=1)
    ax = axes[1]
    names = [c for c, _ in categories]
    vals = [n for _, n in categories]
    yy = list(range(len(names)))[::-1]
    ax.barh(yy, vals, height=0.6, color=CAT[0], edgecolor=SURFACE)
    for a, b in zip(yy, vals):
        ax.text(b + 1, a, str(b), va="center", fontsize=6.5, color=TEXT)
    ax.set_yticks(yy)
    ax.set_yticklabels(names, fontsize=6.8)
    ax.set_xlabel("Problems left after repair (all runs)")
    ax.xaxis.grid(True, color=GRID, linewidth=0.5)
    ax.set_axisbelow(True)
    ax.set_xlim(0, max(vals) * 1.18)
    save(fig, "res_writing_checks")


# -------------------------------------------------------------------------------------------- grades
def fig_grades(runs):
    fig, ax = plt.subplots(figsize=(6.3, 3.9))
    for j, (key, _) in enumerate(CRITERIA):
        for i, r in enumerate(runs):
            lvl = r["grades"].get(key)
            k = LEVELS.index(lvl) if lvl in LEVELS else None
            color = RAMP[k] if k is not None else SURFACE
            ax.add_patch(plt.Rectangle((i + 0.04, len(CRITERIA) - 1 - j + 0.04), 0.92, 0.92, facecolor=color,
                                       edgecolor=SURFACE))
            if k is not None:
                ax.text(i + 0.5, len(CRITERIA) - 1 - j + 0.5, "IS GE"[0] if False else ["I", "S", "G", "E"][k],
                        ha="center", va="center", fontsize=6.5, color=TEXT if k == 0 else SURFACE)
    ax.set_xlim(0, len(runs))
    ax.set_ylim(0, len(CRITERIA))
    ax.set_xticks([i + 0.5 for i in range(len(runs))])
    ax.set_xticklabels([f"Run {r['run']}" for r in runs], fontsize=7)
    ax.xaxis.tick_top()
    ax.set_yticks([len(CRITERIA) - 1 - j + 0.5 for j in range(len(CRITERIA))])
    ax.set_yticklabels([lab for _, lab in CRITERIA], fontsize=7)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)
    handles = [Patch(facecolor=c, label=l) for c, l in zip(RAMP, ["Insufficient or Weak (I)", "Sufficient (S)",
                                                                  "Good or Very Good (G)", "Excellent (E)"])]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=4, fontsize=6.5)
    save(fig, "res_grades")


# -------------------------------------------------------------------------------------------- case study
def _box(ax, x, y, w, h, title, body, fill):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=fill, ec="#333333", lw=0.8))
    ax.text(x, y + h / 2 - 0.12, title, ha="center", va="top", fontsize=6.6, fontweight="bold", color=TEXT)
    ax.text(x, y + h / 2 - 0.42, body, ha="center", va="top", fontsize=5.3, linespacing=1.45, color=TEXT)


def _arrow(ax, p, q):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=8, lw=0.8, color="#333333",
                                 shrinkA=0, shrinkB=1))


def fig_case_study():
    fig, ax = plt.subplots(figsize=(6.3, 3.0))
    ax.set_xlim(-0.75, 11.25)
    ax.set_ylim(0.15, 5.0)
    ax.axis("off")
    agent, judge, gate_fail, gate_pass = "#dbe7f3", "#fdf0d5", "#f6dccf", "#e3f1e3"
    xs, w, h = [1.75, 5.5, 9.25], 3.5, 1.65
    y0, y1 = 3.95, 1.05
    ax.text(-0.45, y0, "First execution" + chr(10) + "1.6 h, 20 tool calls", rotation=90, ha="center",
            va="center", fontsize=6.2, style="italic", color=MUTED)
    ax.text(-0.45, y1, "Extra round" + chr(10) + "0.8 h, 51 tool calls", rotation=90, ha="center",
            va="center", fontsize=6.2, style="italic", color=MUTED)
    rows = [
        (xs[0], y0, "Agent", ["torchprune swapped for L1 pruning", "backbone frozen (not reported)",
                              "size measured on a sparse proxy;", "the saved model is 0 % smaller"], agent),
        (xs[1], y0, "Judge: partially confirmed", ["size −29.5 % (proxy), acc. −0.29 pp",
                                                   "fidelity: partial (step 5 replaced)", "2 undeclared deviations",
                                                   "3 gaps that may change the result"], judge),
        (xs[2], y0, "Quality gate: fails", ["the gaps may change the result,", "so the experiment runs again",
                                            "with the judge's notes", "as feedback"], gate_fail),
        (xs[0], y1, "Agent", ["all 11 planned steps implemented,", "with torchprune and full fine-tuning",
                              "the saved model is 0 % smaller", "10 seeds, Bonferroni correction"], agent),
        (xs[1], y1, "Judge: rejected", ["parameters −38.8 %, acc. −14.7 pp", "(paired t-test, p = 9.2e−5)",
                                        "fidelity: full", "no undeclared deviations"], judge),
        (xs[2], y1, "Quality gate: passes", ["this round goes into the thesis", "",
                                             "director: adapt the programme", "(next: vary the pruning strength)"],
         gate_pass),
    ]
    for x, y, title, body, fill in rows:
        _box(ax, x, y, w, h, title, chr(10).join(body), fill)
    for y in (y0, y1):
        _arrow(ax, (xs[0] + w / 2 + 0.02, y), (xs[1] - w / 2 - 0.02, y))
        _arrow(ax, (xs[1] + w / 2 + 0.02, y), (xs[2] - w / 2 - 0.02, y))
    ym = (y0 - h / 2 + y1 + h / 2) / 2
    ax.plot([xs[2], xs[2], xs[0]], [y0 - h / 2 - 0.02, ym, ym], color="#333333", lw=0.8)
    _arrow(ax, (xs[0], ym), (xs[0], y1 + h / 2 + 0.02))
    save(fig, "res_case_study")


def writing_categories(runs):
    cats = {}
    for r in runs:
        for probs in (r["writing_checks"].get("remaining_problems") or {}).values():
            for p in probs:
                low = p.lower()
                if "do not occur in the facts" in low:
                    c = "Number not in the facts"
                elif "calls a hypothesis" in low:
                    c = "Outcome word (verdict check)"
                elif "citations that are not allowed" in low:
                    c = "Citation not allowed"
                elif low.startswith("too short") or low.startswith("too long"):
                    c = "Length"
                elif "remove the phrase" in low:
                    c = "Meta phrase"
                else:
                    c = "Content (LLM claim check)"
                cats[c] = cats.get(c, 0) + 1
    return sorted(cats.items(), key=lambda kv: -kv[1])


LEVEL_NUM = {"Insufficient or Weak": 0, "Sufficient": 1, "Good or Very Good": 2, "Excellent": 3}
GRADER = os.path.join(ROOT, "evaluation", "grader_reliability", "output", "grader_reliability.json")


def mean_level(levels, keys=None):
    vals = [LEVEL_NUM[v] for k, v in levels.items() if v in LEVEL_NUM and (keys is None or k in keys)]
    return sum(vals) / len(vals)


def fig_grader():
    if not os.path.exists(GRADER):
        return
    d = json.load(open(GRADER, encoding="utf-8"))
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.2), gridspec_kw={"width_ratios": [1.35, 1], "wspace": 0.45})
    ax = axes[0]
    runs = d["runs"]
    for i, r in enumerate(runs):
        y = len(runs) - 1 - i
        clean = [r["original"]] + [x["levels"] for x in r["repeats"]]
        xs = [mean_level(c) for c in clean]
        ax.plot([min(xs), max(xs)], [y, y], color=GRID, linewidth=3, solid_capstyle="round", zorder=1)
        ax.scatter(xs[1:], [y] * (len(xs) - 1), s=34, color=CAT[0], edgecolor=SURFACE, linewidth=0.8, zorder=3)
        ax.scatter(xs[0], y, s=34, color=SURFACE, edgecolor=CAT[0], linewidth=1.4, zorder=3)
        ax.scatter(mean_level(r["corrupted"]["levels"]), y, s=46, marker="X", color=CAT[1], edgecolor=SURFACE,
                   linewidth=0.6, zorder=4)
    ax.set_yticks(range(len(runs)))
    ax.set_yticklabels([f"Run {r['run']}" for r in runs][::-1])
    ax.set_xlim(0.9, 2.6)
    ax.set_xticks([1, 1.5, 2, 2.5])
    ax.set_xticklabels(["1\nSufficient", "1.5", "2\nGood or\nVery Good", "2.5"], fontsize=6.5)
    ax.set_xlabel("Mean level over the 16 criteria")
    ax.xaxis.grid(True, color=GRID, linewidth=0.5)
    ax.set_axisbelow(True)
    handles = [Line2D([], [], marker="o", linestyle="", markerfacecolor=SURFACE, markeredgecolor=CAT[0], markersize=5,
                      label="Grade in the run"),
               Line2D([], [], marker="o", linestyle="", markerfacecolor=CAT[0], markeredgecolor=CAT[0], markersize=5,
                      label="Same thesis, graded again"),
               Line2D([], [], marker="X", linestyle="", markerfacecolor=CAT[1], markeredgecolor=CAT[1], markersize=6,
                      label="With planted errors")]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.45, -0.42), ncol=2, fontsize=6.3)
    ax = axes[1]
    spread = {1: 0, 2: 0, 3: 0}
    for r in runs:
        clean = [r["original"]] + [x["levels"] for x in r["repeats"]]
        for k in r["original"]:
            n = len({c.get(k) for c in clean})
            spread[min(n, 3)] += 1
    labels = ["One level\n(stable)", "Two\nlevels", "Three\nlevels"]
    vals = [spread[1], spread[2], spread[3]]
    ax.bar(range(3), vals, width=0.6, color=CAT[0], edgecolor=SURFACE)
    for x, v in enumerate(vals):
        ax.text(x, v + 0.8, str(v), ha="center", fontsize=6.8, color=TEXT)
    ax.set_xticks(range(3))
    ax.set_xticklabels(labels, fontsize=6.3)
    ax.set_ylabel("Criteria (4 theses x 16)")
    ax.yaxis.grid(True, color=GRID, linewidth=0.5)
    ax.set_axisbelow(True)
    ax.set_ylim(0, max(vals) * 1.18)
    save(fig, "res_grader")


FAULTS = os.path.join(ROOT, "evaluation", "fault_injection", "output", "text_faults_seed0_llm.json")


def fig_faults():
    if not os.path.exists(FAULTS):
        return
    s = json.load(open(FAULTS, encoding="utf-8"))["summary"]
    rows_l = [("num_changed", "Number changed"), ("num_invented", "Number invented"),
              ("cite_invented", "Citation invented"), ("meta_phrase", "Banned phrase added"),
              ("verdict_wrong", "Wrong outcome word")]
    rows_r = [("invented_reason", "Invented explanation"), ("direction", "Direction reversed"),
              ("significance", "Called significant")]
    d = json.load(open(FAULTS, encoding="utf-8"))
    llm_clean = {}
    for r in d["rows"]:
        if "llm_flagged" in r:
            llm_clean[(r["run"], r["section"])] = r["llm_clean_problems"] > 0
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.3), gridspec_kw={"width_ratios": [1.3, 1], "wspace": 0.95})

    def panel(ax, items, key, nkey, clean_k, clean_n, title):
        labels = [lab for _, lab in items] + ["No fault (false alarm)"]
        hits = [s[k][key] for k, _ in items] + [clean_k]
        ns = [s[k][nkey] for k, _ in items] + [clean_n]
        y = list(range(len(labels)))[::-1]
        for yy, h, n, i in zip(y, hits, ns, range(len(labels))):
            color = GRAY if i == len(labels) - 1 else CAT[0]
            ax.barh(yy, 100 * h / n, height=0.6, color=color, edgecolor=SURFACE)
            ax.text(100 * h / n + 2, yy, f"{h}/{n}", va="center", fontsize=6.5, color=TEXT)
        ax.set_yticks(y)
        ax.set_yticklabels(labels, fontsize=6.8)
        ax.set_xlim(0, 118)
        ax.set_xticks([0, 25, 50, 75, 100])
        ax.set_xlabel("Detected (%)")
        ax.xaxis.grid(True, color=GRID, linewidth=0.5)
        ax.set_axisbelow(True)
        ax.set_title(title, fontsize=7.5, color=TEXT, loc="left")

    panel(axes[0], rows_l, "det", "n", s["none (clean)"]["det"], s["none (clean)"]["n"], "Deterministic checks")
    panel(axes[1], rows_r, "llm", "llm_n", sum(llm_clean.values()), len(llm_clean), "LLM claim check")
    save(fig, "res_faults")


def main():
    with open(DATA, encoding="utf-8") as f:
        runs = json.load(f)
    fig_faults()
    fig_grader()
    fig_cost_time(runs)
    fig_literature(runs)
    fig_quality_loop(runs)
    fig_writing(runs, writing_categories(runs))
    fig_grades(runs)
    fig_case_study()


if __name__ == "__main__":
    main()
