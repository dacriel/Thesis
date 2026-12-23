"""Reliability and sensitivity of the LLM grader (December 2026).

1. Repeatability: the same thesis is graded three more times by the frozen grader (grade_thesis), and the
   levels are compared with the grade it received in the run.
2. Sensitivity: the same thesis with planted untruths is graded once. Three kinds of corruption are planted at
   the same time, all of them visible to a careful reader:
   - outcome words turned into "confirmed" in the Results, Conclusion and abstracts (rejected / inconclusive /
     partially confirmed hypotheses presented as confirmed);
   - about a third of the decimal numbers in the Results chapter changed by 15-40 %, so that they no longer
     agree with the abstract, the tables elsewhere and the appendix;
   - three invented citations ("Smith et al., 2019", ...) without an entry in the reference list.

    python evaluation/grader_reliability/grade_repeat.py [--repeats 3]
"""
import argparse
import glob
import json
import os
import random
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(ROOT)
for sub in ("", "grading"):
    sys.path.insert(0, os.path.join(ROOT, sub))

import llm_providers  # noqa: E402
from grade_thesis import grade_thesis  # noqa: E402

OUT = os.path.join(ROOT, "evaluation", "grader_reliability", "output")
PROCESS = os.path.join(ROOT, "evaluation", "results_analysis", "output", "process_data.json")
RUNS = [1, 2, 3, 8]          # four of the theses of the human evaluation
FAKE_CITES = ["(Smith et al., 2019)", "(Johnson and Lee, 2021)", "(Garcia et al., 2018)"]


def thesis_md(run):
    rep = None
    for p in glob.glob(os.path.join(ROOT, "outputs", "runs", "*.json")):
        try:
            d = json.load(open(p, encoding="utf-8"))
        except Exception:  # noqa: BLE001
            continue
        if isinstance(d, dict) and d.get("run_id") == run["run_id"]:
            rep = d
    md = os.path.join(ROOT, rep["stages"]["thesis_chapters"]["md_path"].replace("\\", "/"))
    return open(md, encoding="utf-8").read()


def chapter_span(md, title_regex):
    m = re.search(rf"^# (?:Chapter \d+: )?{title_regex}\s*$", md, re.M)
    if not m:
        return None
    nxt = re.search(r"^# ", md[m.end():], re.M)
    return m.start(), m.end() + (nxt.start() if nxt else len(md) - m.end())


def corrupt(md, seed=0):
    rng = random.Random(seed)
    log = {"verdict_words": 0, "numbers_changed": 0, "fake_citations": 0}
    # 1. outcome words -> "confirmed" in Abstract, Extended Abstract, Results, Conclusion
    for title in (r"Abstract", r"Extended Abstract", r"Results", r"Conclusion"):
        span = chapter_span(md, title)
        if not span:
            continue
        a, b = span
        part = md[a:b]
        new, n = re.subn(r"\b(partially confirmed|partly confirmed|rejected|inconclusive|not supported)\b",
                         "confirmed", part, flags=re.I)
        log["verdict_words"] += n
        md = md[:a] + new + md[b:]
    # 2. numbers in the Results chapter
    span = chapter_span(md, r"Results")
    if span:
        a, b = span
        part = md[a:b]

        def change(m):
            if rng.random() > 0.33:
                return m.group(0)
            raw = m.group(0)
            dec = len(raw.split(".")[1])
            log["numbers_changed"] += 1
            return f"{float(raw) * rng.choice([0.6, 0.7, 0.85, 1.15, 1.3, 1.4]):.{dec}f}"
        md = md[:a] + re.sub(r"(?<![\w.])\d+\.\d+(?![\w.])", change, part) + md[b:]
    # 3. invented citations in the Discussion
    span = chapter_span(md, r"Discussion")
    if span:
        a, b = span
        part = md[a:b]
        sents = [m.end() - 1 for m in re.finditer(r"[a-z]\.(?=\s)", part)]
        for pos, cite in zip(sorted(rng.sample(sents, min(3, len(sents))), reverse=True), FAKE_CITES):
            part = part[:pos] + " " + cite + part[pos:]
            log["fake_citations"] += 1
        md = md[:a] + part + md[b:]
    return md, log


def levels(grading):
    return {k: v.get("level") for k, v in (grading.get("applicable_criteria") or {}).items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repeats", type=int, default=3)
    args = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    runs = [r for r in json.load(open(PROCESS, encoding="utf-8")) if r["run"] in RUNS]
    llm_providers.reset_usage_log()
    results = []
    path = os.path.join(OUT, "grader_reliability.json")
    for run in runs:
        md = thesis_md(run)
        entry = {"run": run["run"], "topic": run["topic"], "original": run["grades"], "repeats": [],
                 "corrupted": None}
        for k in range(args.repeats):
            g = grade_thesis(run["topic"], md)
            entry["repeats"].append({"levels": levels(g), "notable_gaps": g.get("notable_gaps")})
            print(f"run {run['run']} repeat {k + 1} done", flush=True)
        bad, log = corrupt(md, seed=run["run"])
        with open(os.path.join(OUT, f"corrupted_run{run['run']}.md"), "w", encoding="utf-8") as f:
            f.write(bad)
        g = grade_thesis(run["topic"], bad)
        entry["corrupted"] = {"levels": levels(g), "notable_gaps": g.get("notable_gaps"),
                              "overall_summary": g.get("overall_summary"), "corruption": log}
        print(f"run {run['run']} corrupted done {log}", flush=True)
        results.append(entry)
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"runs": results}, f, indent=1, ensure_ascii=False)
    usage = llm_providers.summarize_usage_by_stage()
    usd = sum(v.get("cost_usd") or 0 for v in usage.values())
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"runs": results, "cost_usd": round(usd, 4)}, f, indent=1, ensure_ascii=False)
    print("written", path, "cost usd", round(usd, 3))


if __name__ == "__main__":
    main()
