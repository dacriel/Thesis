"""LLM side of the human evaluation (E5): the grader rates the same reading versions as the human raters.

Part A: the frozen grader (grading/grade_thesis.py, both passes) rates each reading version REPEATS times. It gets
thesis.md up to the appendices, which is the text of thesis_leesversie.pdf, and no process data: the process context
is the grader's own fallback sentence for a thesis without a run report. Only the fourteen criteria of the rating
form are used. The level of a criterion is the most frequent one; in a tie the lowest of the tied levels, which
follows the grader's own rule to choose the lower level when in doubt.

Part B: the same model answers questions B1 to B8 of the rating form, word for word as the raters get them.

The text has no images, so the grader does not see the figures that the raters see in the PDF.
Results are saved after every call, and finished calls are skipped when the script is started again.

    python evaluation/human_eval/grade_reading_versions.py [--runs 1 2 3 4 6 8] [--repeats 5] [--repeats-b 5]
                                                           [--max-eur 5] [--summary]
"""
import argparse
import glob
import hashlib
import json
import os
import sys
import time
from collections import Counter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(ROOT)
for sub in ("", "grading"):
    sys.path.insert(0, os.path.join(ROOT, sub))

import llm_providers  # noqa: E402
import grade_thesis as gt  # noqa: E402

OUT = os.path.join(ROOT, "evaluation", "human_eval", "output", "grader_reading_versions.json")
NO_PROCESS = "(geen pipeline-procesverslag beschikbaar voor dit onderwerp)"  # fallback of _load_process_context
RUNS = {
    1: "Accuracy-memory_trade-offs_of_Bloom_filter*_20261029_144546",
    2: "Simulated_annealing*_20261029_194953",
    3: "Learned_index_structures*_20261030_065842",
    4: "TCP_congestion_control*_20261102_180640",
    6: "Coverage-guided*_20261104_213125",
    8: "neural_architecture_design_for_image_classification*_20261110_062357",
}
FORM = [("A1", "research"), ("A2", "critical_processing"), ("A3", "problem_insight"), ("A4", "research_question"),
        ("A5", "methodology_quality"), ("A6", "applying_knowledge"), ("A7", "conceptual_thinking"),
        ("A8", "dealing_with_uncertainty"), ("A9", "justifying_choices"), ("A10", "critical_analysis"),
        ("A11", "clear_communication"), ("A12", "reflection"), ("A13", "scientific_integrity"),
        ("A14", "ethical_conduct")]
LEVELS = ["Insufficient or Weak", "Sufficient", "Good or Very Good", "Excellent"]
ANSWERS = ["no", "partly", "yes", "cannot tell"]

PART_B = """Read the document below completely. Then answer the questions about it. Judge the document as it is.

Answer B1 to B7 with "yes", "partly", "no" or "cannot tell". For every answer other than "yes", give the section it is
about in "where" and a short reason. These questions only check whether something is present and consistent.

B1 For each experiment, does the text name the data that was used (a named dataset, or how the data was generated)?
B2 For each experiment, does the text state how many repetitions (runs or seeds) each condition had?
B3 For each experiment, does the text name the statistical test or decision rule that decides the outcome?
B4 Does every experiment end with an explicit outcome (confirmed, partially confirmed, rejected or inconclusive)?
B5 Does each outcome match the numbers reported for that experiment (for example, no "confirmed" when the reported difference is not significant)?
B6 Take the main quantitative claim in the abstract. Does the same number appear in the results chapter?
B7 Do the numbers in the result tables match the numbers in the text that discusses them?
B8 What is the most serious problem you found in this document, if any?

Answer only with valid JSON in this format:
{"B1": {"answer": "...", "where": "...", "reason": "..."}, ..., "B7": {"answer": "...", "where": "...", "reason": "..."}, "B8": "..."}

DOCUMENT:
"""


def load(run):
    folders = glob.glob(os.path.join(ROOT, "outputs", "final", RUNS[run]))
    assert len(folders) == 1, (run, folders)
    md = open(os.path.join(folders[0], "thesis.md"), encoding="utf-8").read()
    topic = json.load(open(os.path.join(folders[0], "grading_report_full_data.json"), encoding="utf-8"))["topic"]
    cut = md.find("\n# Appendices")
    assert cut != -1, run
    return topic, md[:cut].rstrip() + "\n"


def grade_a(topic, text):
    first = gt._generate_initial_grading(topic, text, NO_PROCESS)
    first_levels = {k: first["applicable_criteria"][k]["level"] for _, k in FORM}
    final = gt._critique_and_revise_grading(text, first)
    return {"first_pass_levels": first_levels,
            "levels": {k: final["applicable_criteria"][k]["level"] for _, k in FORM},
            "justifications": {k: final["applicable_criteria"][k].get("justification") for _, k in FORM},
            "notable_gaps": final.get("notable_gaps"), "overall_summary": final.get("overall_summary"),
            "revision_notes": final.get("revision_notes")}


def answer_b(text, tries=3):
    for attempt in range(tries):
        try:
            r = gt.client.chat.completions.create(
                model=gt.MODEL, max_tokens=2500, response_format={"type": "json_object"},
                messages=[{"role": "user", "content": PART_B + text}])
            d = json.loads(r.choices[0].message.content)
            for k in [f"B{i}" for i in range(1, 8)]:
                d[k]["answer"] = d[k]["answer"].strip().lower()
                assert d[k]["answer"] in ANSWERS, (k, d[k]["answer"])
            assert isinstance(d["B8"], (str, dict)), "B8"
            return d
        except Exception as e:  # noqa: BLE001
            if attempt == tries - 1:
                raise
            print(f"  part B attempt {attempt + 1} failed ({e}), trying again", flush=True)
            time.sleep(5 * (attempt + 1))


def most_frequent(values, order):
    """Most frequent value; in a tie the first of the tied values in `order`. Returns (value, tie)."""
    n = Counter(values)
    top = [v for v in order if n[v] == max(n.values())]
    return top[0], len(top) > 1


def summarise(data):
    for run, e in sorted(data["runs"].items(), key=lambda x: int(x[0])):
        a, b = e["part_a"], e["part_b"]
        if a:
            e["majority_a"] = {k: dict(zip(("level", "tie"), most_frequent([g["levels"][k] for g in a], LEVELS)))
                               for _, k in FORM}
            score = sum(LEVELS.index(v["level"]) for v in e["majority_a"].values()) / len(FORM)
            c = Counter(v["level"] for v in e["majority_a"].values())
            print(f"run {run} A n={len(a)} mean={score:.2f} ties={sum(v['tie'] for v in e['majority_a'].values())} "
                  + " ".join(f"{c[lv]}x{lv.split()[0]}" for lv in reversed(LEVELS)))
        if b:
            e["majority_b"] = {q: dict(zip(("answer", "tie"), most_frequent([g[q]["answer"] for g in b], ANSWERS)))
                               for q in [f"B{i}" for i in range(1, 8)]}
            print(f"run {run} B n={len(b)} " + " ".join(f"{q}={v['answer']}" for q, v in e["majority_b"].items()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, nargs="+", default=list(RUNS))
    ap.add_argument("--repeats", type=int, default=5)
    ap.add_argument("--repeats-b", type=int, default=5)
    ap.add_argument("--max-eur", type=float, default=5.0)
    ap.add_argument("--summary", action="store_true", help="only summarise the stored results, no calls")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    data = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {"model": gt.MODEL, "cost_usd": 0.0,
                                                                               "runs": {}}
    spent_before = data["cost_usd"]

    def save():
        usd = sum(v.get("cost_usd") or 0 for v in llm_providers.summarize_usage_by_stage().values())
        data["cost_usd"] = round(spent_before + usd, 4)
        tmp = OUT + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=1, ensure_ascii=False)
        os.replace(tmp, OUT)
        return data["cost_usd"] * llm_providers.EUR_PER_USD

    if not args.summary:
        llm_providers.reset_usage_log()
        for run in args.runs:
            topic, text = load(run)
            digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
            e = data["runs"].setdefault(str(run), {"topic": topic, "text_sha256": digest, "words": len(text.split()),
                                                   "part_a": [], "part_b": []})
            assert e["text_sha256"] == digest, f"text of run {run} changed"
            for part, n, call in (("part_a", args.repeats, lambda: grade_a(topic, text)),
                                  ("part_b", args.repeats_b, lambda: answer_b(text))):
                while len(e[part]) < n:
                    if data["cost_usd"] * llm_providers.EUR_PER_USD >= args.max_eur:
                        print(f"STOP: cost limit of {args.max_eur} euro reached")
                        save()
                        return
                    e[part].append(call())
                    print(f"run {run} {part} {len(e[part])}/{n} done, total {save():.2f} euro", flush=True)
    summarise(data)
    print(f"total {save():.2f} euro, written {OUT}")


if __name__ == "__main__":
    main()
