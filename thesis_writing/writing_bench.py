"""Testbank voor de schrijfstap (27 okt 2026): herschrijft de thesis van een AFGERONDE run vanuit haar
checkpoints, zonder iets opnieuw uit te voeren, en print meetbare kwaliteitscijfers. Eén poging kost 1-5
minuten en enkele centen i.p.v. een volledige run van uren.

    python thesis_writing/writing_bench.py <run-id> [--writer gpt-5.5] [--grade] [--out thesis_writing/bench]

Cijfers: woorden per hoofdstuk en per experiment in Method, secties met problemen vóór/na herstel, de
overgebleven problemen, verwijderde (onverifieerbare) feiten, en de LLM-kost per stage."""
import argparse
import json
import os
import re
import sys
import time

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)
for sub in ("", "thesis_writing", "research_design", "grading"):
    sys.path.insert(0, os.path.join(ROOT, sub))

CHECKPOINT_ROOT = os.path.join("pipeline_runs", "checkpoints")


def _load(run_dir: str, name: str):
    path = os.path.join(run_dir, f"{name}.json")
    if not os.path.isfile(path):
        return None
    with open(path, encoding="utf-8") as f:
        return json.load(f)["result"]


def experiments_from_checkpoints(run_id: str) -> tuple[str, dict, list[dict]]:
    """(topic, programme, experiments) zoals run_pipeline.py ze aan write_thesis_chapters() geeft."""
    from research_director import apply_decision
    run_dir = os.path.join(CHECKPOINT_ROOT, run_id)
    with open(os.path.join(run_dir, "_run.json"), encoding="utf-8") as f:
        topic = json.load(f)["topic"]
    programme = _load(run_dir, "research_programme")
    planned = [dict(h, origin="planned") for h in programme["hypotheses"]]
    remaining, current = planned[1:], planned[0]
    experiments, decisions, i = [], [], 0
    while current is not None:
        i += 1
        design = _load(run_dir, f"experiment_{i}_design")
        if design is None:
            break
        rounds, r = [], 0
        while True:
            suffix = "" if r == 0 else f"_kwaliteitsronde{r}"
            ex, it = _load(run_dir, f"experiment_{i}_execution{suffix}"), _load(run_dir, f"experiment_{i}_interpretation{suffix}")
            if ex is None or it is None:
                break
            rounds.append((r, ex, it))
            r += 1
        if rounds:
            quality_log = [{"round": r, "fidelity": it["fidelity_to_specification"]["assessment"],
                            "hypothesis_verdict": it["hypothesis_verdict"]["verdict"],
                            "answer_excerpt": (it.get("answer_to_research_question") or "")[:400]}
                           for r, _, it in rounds]
            _, ex, it = rounds[-1]
            experiments.append({"index": i, "hypothesis_entry": current, "spec": design["final_spec"],
                                "exec_report": ex, "interpretation": it, "quality_log": quality_log})
        decision = _load(run_dir, f"research_director_after_{i}")
        if decision is None:
            break
        decision = dict(decision, after_experiment=i)
        decisions.append(decision)
        current = apply_decision(decision, current, i, remaining)
    programme["director_decisions"] = decisions
    programme["executed_hypotheses"] = [{"index": e["index"], "hypothesis": e["hypothesis_entry"]["hypothesis"],
                                         "origin": e["hypothesis_entry"]["origin"]} for e in experiments]
    return topic, programme, experiments


def chapter_words(md: str) -> dict:
    from llm_text import word_count
    out = {}
    for m in re.finditer(r"^# (Chapter \d+: [^\n]+|Abstract|Extended Abstract)\n(.*?)(?=^# |\Z)", md, re.S | re.M):
        out[m.group(1)] = word_count(m.group(2))
    return out


def method_words_per_experiment(method_md: str) -> dict:
    from llm_text import word_count
    parts = re.split(r"^## (Experiment \d+)[^\n]*$", method_md, flags=re.M)
    return {parts[k]: word_count(parts[k + 1]) for k in range(1, len(parts) - 1, 2)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run_id")
    ap.add_argument("--writer", help="schrijfmodel (standaard: llm_providers.py, stage thesis_writing)")
    ap.add_argument("--grade", action="store_true", help="ook de beoordeling draaien")
    ap.add_argument("--out", default="thesis_writing/bench")
    args = ap.parse_args()

    import llm_providers
    import write_thesis_chapters as w
    topic, programme, experiments = experiments_from_checkpoints(args.run_id)
    model = args.writer or w.MODEL
    print(f"Run {args.run_id}: {len(experiments)} experiment(en), schrijfmodel {model}\n")

    llm_providers.reset_usage_log()
    t0 = time.time()
    chapters = w.write_thesis_chapters(topic, model=model, programme=programme, experiments=experiments)
    md_path, _, _ = w.save_thesis_chapters(chapters, folder=args.out)
    duration = time.time() - t0

    with open(md_path, encoding="utf-8") as f:
        md = f.read()
    checks = chapters.get("writing_checks") or {}
    removed = sum(len(s.get("removed_facts") or []) for s in chapters.get("fact_sheets") or [])
    kept = sum(sum(len(v) for v in s["facts"].values()) for s in chapters.get("fact_sheets") or [])
    metrics = {
        "run_id": args.run_id, "writer": model, "mode": chapters.get("writing_mode"),
        "duration_sec": round(duration, 1),
        "chapter_words": chapter_words(md),
        "method_words_per_experiment": method_words_per_experiment(chapters["method"]),
        "facts_kept": kept, "facts_removed_unverifiable": removed,
        "sections": checks.get("sections"),
        "sections_with_problems_before_repair": checks.get("sections_with_problems_before_repair"),
        "repair_rounds_total": checks.get("repair_rounds_total"),
        "sections_with_remaining_problems": checks.get("sections_with_remaining_problems"),
        "remaining_problems": checks.get("remaining_problems"),
        "abstract_checks": checks.get("abstract_checks"),
        "literature_links": len((chapters.get("discussion_preparation") or {}).get("literature_links") or []),
        "literature_links_dropped": len((chapters.get("discussion_preparation") or {}).get("dropped_links") or []),
        "usage_by_stage": llm_providers.summarize_usage_by_stage(),
        "md_path": md_path,
    }
    if args.grade:
        from grade_thesis import grade_thesis
        grading = grade_thesis(topic, md)
        metrics["grading"] = {k: v.get("level") for k, v in (grading.get("applicable_criteria") or {}).items()}
        metrics["grading_overall"] = grading.get("overall_assessment") or grading.get("overall")
    metrics_path = md_path[:-3] + "_bench.json"
    with open(metrics_path, "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2, ensure_ascii=False)
    print("\n" + json.dumps({k: v for k, v in metrics.items() if k not in ("remaining_problems", "usage_by_stage")},
                            indent=2, ensure_ascii=False))
    print(f"\nVolledige cijfers: {metrics_path}")


if __name__ == "__main__":
    main()
