"""Ablation of the writing stage (December 2026). Rewrites the thesis of a FINISHED evaluation run from its
checkpoints, with part of the writing architecture switched off, and stores the result next to the original
so that the grounding audit (E1) can compare them. Nothing is executed again and the frozen pipeline code is
not changed: the components are switched off here, by replacing functions at run time.

    python evaluation/ablation/run_ablation.py <run-id> --variant no_checks [--grade]
    python evaluation/ablation/run_ablation.py <run-id> --variant single_call [--grade]

Variants
- full         : the frozen writing stage as is (reference; not needed for the eight evaluation runs, whose
                 own thesis is the reference).
- no_checks    : structured writing (fact sheets, section plans) but without the deterministic checks, the
                 LLM claim check and the repair rounds; every section is accepted as first written.
- single_call  : no structured writing at all: one LLM call per chapter from the raw experiment material, the
                 approach the pipeline used before the structured writing stage (and still uses as fallback).

The experiments given to the writer are the same as in the original run: per experiment the round that the
quality loop kept (the round that passed the gate, otherwise the best round by run_pipeline._quality_rank).
"""
import argparse
import json
import os
import sys
import time

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(ROOT)
for sub in ("", "thesis_writing", "research_design", "grading", "interpretation", "execution", "literature"):
    sys.path.insert(0, os.path.join(ROOT, sub))
import paths  # noqa: E402

OUT_ROOT = os.path.join(ROOT, "evaluation", "ablation", "output")


def _load(run_dir: str, name: str):
    path = os.path.join(run_dir, f"{name}.json")
    if not os.path.isfile(path):
        return None
    with open(path, encoding="utf-8") as f:
        return json.load(f)["result"]


def experiments_as_in_run(run_id: str) -> tuple[str, dict, list[dict]]:
    """Same as writing_bench.experiments_from_checkpoints, but with the round selection of the quality loop."""
    from research_director import apply_decision
    from run_pipeline import _quality_rank, _quality_gate_passed
    run_dir = os.path.join(paths.CHECKPOINTS, run_id)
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
            ex = _load(run_dir, f"experiment_{i}_execution{suffix}")
            it = _load(run_dir, f"experiment_{i}_interpretation{suffix}")
            if ex is None or it is None:
                break
            rounds.append((r, ex, it))
            r += 1
        if rounds:
            quality_log = [{"round": r, "fidelity": it["fidelity_to_specification"]["assessment"],
                            "hypothesis_verdict": it["hypothesis_verdict"]["verdict"],
                            "answer_excerpt": (it.get("answer_to_research_question") or "")[:400]}
                           for r, _, it in rounds]
            passed = [x for x in rounds if _quality_gate_passed(x[2])]
            if passed:
                kept = passed[0]
            else:
                kept, best = rounds[0], _quality_rank(rounds[0][1], rounds[0][2])
                for x in rounds[1:]:
                    rank = _quality_rank(x[1], x[2])
                    if rank > best:
                        kept, best = x, rank
            _, ex, it = kept
            experiments.append({"index": i, "hypothesis_entry": current, "spec": design["final_spec"],
                                "exec_report": ex, "interpretation": it, "quality_log": quality_log,
                                "kept_round": kept[0]})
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


def switch_off(variant: str):
    """Replace the checked parts of the writing stage at run time. Returns a description of what was changed."""
    import chapter_plans
    import write_thesis_chapters as w
    import writing_checks
    if variant == "no_checks":
        def no_problems(*_a, **_k):
            return []
        writing_checks.deterministic_problems = no_problems
        writing_checks.llm_problems = no_problems
        chapter_plans.deterministic_problems = no_problems
        chapter_plans.llm_problems = no_problems
        return "deterministic checks, LLM claim check and repair rounds switched off (sections and abstracts)"
    if variant == "single_call":
        def no_structure(*_a, **_k):
            raise RuntimeError("structured writing switched off for the ablation")
        w._write_structured_chapters = no_structure
        return "structured writing switched off: one LLM call per chapter (the fallback path)"
    if variant == "full":
        return "nothing switched off"
    raise SystemExit(f"unknown variant {variant}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run_id")
    ap.add_argument("--variant", required=True, choices=["full", "no_checks", "single_call"])
    ap.add_argument("--grade", action="store_true")
    args = ap.parse_args()

    import llm_providers
    import write_thesis_chapters as w
    topic, programme, experiments = experiments_as_in_run(args.run_id)
    what = switch_off(args.variant)
    out = os.path.join(OUT_ROOT, args.variant)
    os.makedirs(out, exist_ok=True)
    print(f"Run {args.run_id}: {len(experiments)} experiment(s); variant {args.variant}: {what}\n")

    llm_providers.reset_usage_log()
    t0 = time.time()
    chapters = w.write_thesis_chapters(topic, programme=programme, experiments=experiments)
    md_path, json_path, _ = w.save_thesis_chapters(chapters, folder=out)
    meta = {"run_id": args.run_id, "topic": topic, "variant": args.variant, "switched_off": what,
            "writing_mode": chapters.get("writing_mode"), "kept_rounds": {e["index"]: e["kept_round"] for e in experiments},
            "duration_sec": round(time.time() - t0, 1), "md_path": md_path, "json_path": json_path,
            "writing_checks": chapters.get("writing_checks")}
    if args.grade:
        from grade_thesis import grade_thesis
        with open(md_path, encoding="utf-8") as f:
            grading = grade_thesis(topic, f.read())
        meta["grading"] = grading
    usage = llm_providers.summarize_usage_by_stage()
    meta["usage_by_stage"] = usage
    usd = sum(v.get("cost_usd") or 0 for v in usage.values())
    meta["cost"] = {"usd": round(usd, 4), "eur": round(usd * llm_providers.EUR_PER_USD, 2)}
    meta_path = md_path[:-3] + "_ablation.json"
    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=1, ensure_ascii=False)
    print(json.dumps({k: v for k, v in meta.items() if k not in ("grading", "usage_by_stage", "writing_checks")},
                     indent=1, ensure_ascii=False))
    print("written:", meta_path)


if __name__ == "__main__":
    main()
