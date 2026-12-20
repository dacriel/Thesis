"""Compare four ways of writing the thesis for the same eight runs (December 2026).

  full         the thesis the pipeline wrote in the run (structured writing with all checks)
  no_checks    the same structured writing, with the deterministic and LLM checks switched off
  single_call  one LLM call per chapter (the fallback path), no section plans, no checks
  naive        one prompt to a strong model, with only the topic: no experiment, no literature search

The comparison uses the E1 audit (no LLM): result numbers traced to the run's own sources, references looked
up in OpenAlex, citations without a reference. For the naive theses the numbers are traced to the sources of
the run with the same topic, to show whether they agree with what was actually measured. A coarse outcome check
counts sentences that give a hypothesis an outcome no experiment received.

    python evaluation/ablation/analyse_variants.py [--offline]
"""
import argparse
import glob
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "evaluation"))
sys.path.insert(0, os.path.join(ROOT, "evaluation", "grounding_audit"))
from run_data import load_json, run_reports, thesis_path  # noqa: E402
import audit_thesis as A  # noqa: E402

PROCESS = os.path.join(ROOT, "evaluation", "results_analysis", "output", "process_data.json")
OUT = os.path.join(ROOT, "evaluation", "ablation", "output", "variant_comparison.json")
LABEL = {"bevestigd": "confirmed", "gedeeltelijk_bevestigd": "partially confirmed", "verworpen": "rejected",
         "niet_conclusief": "inconclusive"}
TEXT_CHAPTERS = ["abstract", "extended_abstract", "introduction", "literature_review", "method", "results",
                 "discussion", "conclusion", "reflection"]
OUTCOME_CHAPTERS = ["abstract", "extended_abstract", "results", "discussion", "conclusion"]


def kept_round(e):
    fid = {"volledig": 3, "gedeeltelijk": 2, "sterk_vereenvoudigd": 1}
    passed = [r for r in e["rounds"] if r.get("gate_passed")]
    if passed:
        return passed[0]
    return max(e["rounds"], key=lambda r: (0, 0, 0) if not r.get("success") else
               (1, fid.get(r.get("fidelity"), 0), int(r.get("verdict") != "niet_conclusief")))


def outcomes_present(run):
    out = set()
    for e in run["experiments"]:
        r = kept_round(e)
        if r.get("success"):
            out.add(LABEL.get(r.get("verdict"), "no result"))
        else:                       # a failed execution: the judge calls it inconclusive, so that word is correct
            out.update({"no result", "inconclusive"})
    return out


def outcome_mismatches(chapters, present):
    """Sentences about a hypothesis with an outcome word that no experiment received (coarse)."""
    hits = []
    for ch in OUTCOME_CHAPTERS:
        for s in A._sentences(chapters.get(ch) or ""):
            low = " " + s.lower() + " "
            if "hypothes" not in low or "null hypothes" in low:
                continue
            words = set()
            if re.search(r"\b(partially|partly) (confirmed|supported)\b", low):
                words.add("partially confirmed")
            if re.search(r"(?<!partially )(?<!partly )(?<!not )(?<!n't )\bconfirmed\b", low):
                words.add("confirmed")
            if re.search(r"(?<!not )\brejected\b", low):
                words.add("rejected")
            if "inconclusive" in low:
                words.add("inconclusive")
            if len(words) != 1:          # none, or an enumeration of possible outcomes
                continue
            w = words.pop()
            if w not in present:
                hits.append({"chapter": ch, "word": w, "sentence": s.strip()[:300]})
    return hits


def summarise_audit(res):
    n, r = res["numbers"], res["references"]
    untraced_result = [u for u in n["untraced"] if u["result_number"] and u["chapter"] in A.RESULT_CHAPTERS]
    return {"result_numbers": n["result_numbers_in_result_chapters"],
            "result_traced_share": n["result_numbers_traceable_share"],
            "expected_by_chance": n["result_numbers_expected_by_chance"],
            "discriminative": n["discriminative_result_numbers"],
            "discriminative_traced_share": n["discriminative_traceable_share"],
            "untraced_result_numbers": len(untraced_result),
            "untraced_examples": [u["number"] + " | " + u["sentence"][:160] for u in untraced_result[:8]],
            "references": r["n_references"], "reference_status": r["status_counts"],
            "nonexistent_references": r["nonexistent"],
            "citations_without_reference": len(r["intext_without_reference"])}


def words(chapters):
    return sum(len((chapters.get(c) or "").split()) for c in TEXT_CHAPTERS)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--runs", type=int, nargs="*", help="only these runs (for a quick test)")
    ap.add_argument("--out", default=OUT)
    args = ap.parse_args()
    runs = load_json(PROCESS)
    reports = {}
    for p in run_reports():
        try:
            d = load_json(p)
        except Exception:  # noqa: BLE001
            continue
        if isinstance(d, dict) and d.get("run_id"):
            reports[d["run_id"]] = d
    ablations = {}
    for p in glob.glob(os.path.join(ROOT, "evaluation", "ablation", "output", "*", "*_ablation.json")):
        d = load_json(p)
        ablations[(d["run_id"], d["variant"])] = d
    naive = {}
    for p in glob.glob(os.path.join(ROOT, "evaluation", "baseline_comparison", "output", "naive_codex_*.md")):
        naive[os.path.basename(p)] = p

    rows = []
    for run in runs:
        if args.runs and run["run"] not in args.runs:
            continue
        report = reports[run["run_id"]]
        orig = load_json(thesis_path(report))
        sources = A.run_sources(report, orig)
        evp = A.evidence_path(orig)
        evidence = load_json(evp) if evp else []
        present = outcomes_present(run)
        variants = {"full": (orig, {"grades": run["grades"], "cost_eur": None})}
        for v in ("no_checks", "single_call"):
            ab = ablations.get((run["run_id"], v))
            if ab:
                th = load_json(os.path.join(ROOT, ab["json_path"]) if not os.path.isabs(ab["json_path"]) else ab["json_path"])
                grades = {k: x.get("level") for k, x in ((ab.get("grading") or {}).get("applicable_criteria") or {}).items()}
                variants[v] = (th, {"grades": grades, "cost_eur": ab["cost"]["eur"]})
        for v, (th, extra) in variants.items():
            chapters = {k: x for k, x in th.items() if isinstance(x, str)}
            res, _ = A.audit(chapters, th.get("references") or "", sources, evidence, claims=0, offline=args.offline)
            rows.append({"run": run["run"], "short": run["short"], "variant": v, "words": words(chapters),
                         **summarise_audit(res), "outcomes_present": sorted(present),
                         "outcome_mismatches": outcome_mismatches(chapters, present), **extra})
            print(run["run"], v, rows[-1]["words"], rows[-1]["discriminative_traced_share"],
                  rows[-1]["untraced_result_numbers"], rows[-1]["nonexistent_references"],
                  len(rows[-1]["outcome_mismatches"]), flush=True)
        slug = re.sub(r"[^A-Za-z0-9]+", "_", run["topic"])[:45]
        match = [p for n, p in naive.items() if n.startswith("naive_codex_" + slug[:30])]
        if match:
            text = open(match[0], encoding="utf-8").read()
            body = re.split(r"^#+\s*\d*\.?\s*References\s*$", text, flags=re.M)[0]
            res, _ = A.audit({"results": body}, text, sources, [], claims=0, offline=args.offline)
            rows.append({"run": run["run"], "short": run["short"], "variant": "naive", "words": len(body.split()),
                         **summarise_audit(res), "naive_path": os.path.relpath(match[0], ROOT),
                         "says_illustrative": bool(re.search(r"illustrative|hypothetical|placeholder|replace .*with .*(own|actual|real)",
                                                             text, re.I))})
            print(run["run"], "naive", rows[-1]["words"], rows[-1]["result_traced_share"],
                  rows[-1]["expected_by_chance"], rows[-1]["nonexistent_references"], flush=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=1, ensure_ascii=False)
    print("written", args.out)


if __name__ == "__main__":
    main()
