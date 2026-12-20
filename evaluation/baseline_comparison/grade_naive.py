"""E2: grade the naive single-prompt theses with the frozen grader (December 2026).

The grader normally loads process data from the latest run report with the same topic. A naive thesis has no
run, so that loader is replaced by the message the grader gets when no report exists. Two of the sixteen
criteria (organisational skills, implementation) lean on that process data; the comparison in chapter 5 uses
the other fourteen.

    python evaluation/baseline_comparison/grade_naive.py
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(ROOT)
for sub in ("", "grading"):
    sys.path.insert(0, os.path.join(ROOT, sub))

import llm_providers  # noqa: E402
import grade_thesis as G  # noqa: E402

G._load_process_context = lambda topic: "(geen pipeline-procesverslag beschikbaar voor dit onderwerp)"
OUT = os.path.join(ROOT, "evaluation", "baseline_comparison", "output", "naive_grades.json")
PROCESS = os.path.join(ROOT, "evaluation", "results_analysis", "output", "process_data.json")


def main():
    runs = json.load(open(PROCESS, encoding="utf-8"))
    llm_providers.reset_usage_log()
    rows = []
    for p in sorted(glob.glob(os.path.join(ROOT, "evaluation", "baseline_comparison", "output", "naive_codex_*.md"))):
        meta = json.load(open(p[:-3] + ".json", encoding="utf-8"))
        topic = meta["topic"]
        run = next(r for r in runs if r["topic"].lower() == topic.lower())
        text = open(p, encoding="utf-8").read()
        g = G.grade_thesis(run["topic"], text)
        levels = {k: v.get("level") for k, v in (g.get("applicable_criteria") or {}).items()}
        rows.append({"run": run["run"], "file": os.path.basename(p), "levels": levels,
                     "notable_gaps": g.get("notable_gaps"), "overall_summary": g.get("overall_summary")})
        print(run["run"], levels, flush=True)
        with open(OUT, "w", encoding="utf-8") as f:
            json.dump({"rows": rows}, f, indent=1, ensure_ascii=False)
    usage = llm_providers.summarize_usage_by_stage()
    usd = sum(v.get("cost_usd") or 0 for v in usage.values())
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump({"rows": rows, "cost_usd": round(usd, 4)}, f, indent=1, ensure_ascii=False)
    print("written", OUT, "cost usd", round(usd, 3))


if __name__ == "__main__":
    main()
