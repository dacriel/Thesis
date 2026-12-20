"""Collects the process data of the eight evaluation runs (architecture-v1.1) into one JSON file for the
results chapter: cost and time per stage, the literature funnel, design validation, every execution round
with the judge's verdict and the gate, the consistency rules, the research director, the writing checks and
the grades per criterion. Only reads stored files; no LLM, no network.

    python evaluation/results_analysis/collect.py      -> evaluation/results_analysis/output/process_data.json
"""
import glob
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, ROOT)
import paths  # noqa: E402

OUT = os.path.join(ROOT, "evaluation", "results_analysis", "output")
RUNS = [  # (run number, checkpoint prefix, short name)
    (1, "20261029_002416", "Bloom filters & HyperLogLog"),
    (2, "20261029_153334", "TSP metaheuristics"),
    (3, "20261030_045732", "Learned indexes vs B-trees"),
    (4, "20261102_144345", "TCP congestion control"),
    (5, "20261102_232554", "Membership inference"),
    (6, "20261104_154131", "Coverage-guided fuzzing"),
    (7, "20261106_190853", "GBDT vs neural networks"),
    (8, "20261109_113653", "NAS for microcontrollers"),
]
STAGE_GROUPS = {  # stage_usage key -> group
    "literature_outline": "Literature", "literature_relevance_check": "Literature",
    "literature_extraction": "Literature", "literature_hallucination_check": "Literature",
    "literature_publication_status": "Literature", "literature_chapter_writing": "Literature",
    "hypothesis_formulation": "Programme and design", "research_programme": "Programme and design",
    "experiment_design": "Programme and design", "experiment_validation": "Programme and design",
    "dataset_resolution": "Agent (execution)", "code_generation": "Agent (execution)",
    "interpretation": "Judge and director", "research_director": "Judge and director",
    "thesis_facts": "Writing", "thesis_writing": "Writing", "thesis_checks": "Writing",
    "grading": "Grading",
}


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def checkpoint(run_dir, name):
    p = os.path.join(run_dir, f"{name}.json")
    return load(p)["result"] if os.path.isfile(p) else None


def report_for(prefix):
    found = []
    for p in glob.glob(os.path.join(ROOT, paths.RUNS, "*.json")):
        try:
            d = load(p)
        except (OSError, json.JSONDecodeError):
            continue
        if isinstance(d, dict) and str(d.get("run_id", "")).startswith(prefix):
            found.append(d)
    complete = [d for d in found if d.get("final_status") == "compleet"]
    return (complete or found)[-1]


def stage_group(name):
    if name.startswith("literature"):
        return "Literature"
    if name == "research_programme" or name.endswith("_design"):
        return "Programme and design"
    if "_execution" in name:
        return "Agent (execution)"
    if "_interpretation" in name or name.startswith("research_director"):
        return "Judge and director"
    if name == "thesis_chapters":
        return "Writing"
    if name == "thesis_grading":
        return "Grading"
    return None


def group_cost(per_stage_usd):
    out = {}
    for name, usd in (per_stage_usd or {}).items():
        g = stage_group(name)
        if g:
            out[g] = round(out.get(g, 0) + (usd or 0), 4)
    return out


def group_time(stages):
    out = {}
    for name, info in stages.items():
        if not isinstance(info, dict) or "duration_seconds" not in info:
            continue
        if name.startswith("literature"):
            g = "Literature"
        elif name in ("research_programme",) or name.endswith("_design"):
            g = "Programme and design"
        elif "_execution" in name:
            g = "Agent (execution)"
        elif "_interpretation" in name or name.startswith("research_director"):
            g = "Judge and director"
        elif name == "thesis_chapters":
            g = "Writing"
        elif name == "thesis_grading":
            g = "Grading"
        else:
            continue
        out[g] = out.get(g, 0) + info["duration_seconds"]
    return {k: round(v / 3600, 3) for k, v in out.items()}


def round_record(ex, it, stage_info):
    trace = ex.get("agent_trace") or []
    explores = [t for t in trace if t.get("kind") == "explore"]
    rec = {
        "duration_h": round((stage_info or {}).get("duration_seconds", 0) / 3600, 3),
        "cost_usd": (stage_info or {}).get("cost_usd"),
        "success": ex.get("success"),
        "tool_calls": ex.get("agent_tool_calls"),
        "explore_calls": len(explores),
        "explore_failed": sum(1 for t in explores if t.get("success") is False),
        "killed": sum(1 for t in trace if t.get("killed")),
        "final_error": (ex.get("final_error") or "")[:300] or None,
    }
    if it:
        fid, ver, mv = it["fidelity_to_specification"], it["hypothesis_verdict"], it.get("measurement_validity") or {}
        checklist = [c for c in it.get("step_checklist") or [] if isinstance(c, dict)]
        rec.update({
            "verdict": ver["verdict"], "verdict_original": ver.get("verdict_original"),
            "fidelity": fid["assessment"], "fidelity_llm": fid.get("assessment_llm"),
            "measurement_valid": mv.get("valid"),
            "gate_passed": bool((it.get("quality_gate") or {}).get("passed")),
            "gate_reason": (it.get("quality_gate") or {}).get("reason"),
            "consistency_notes": it.get("consistency_notes") or [],
            "steps": len(checklist),
            "steps_status": [c.get("status") for c in checklist],
            "undeclared_deviations": len([u for u in it.get("undeclared_deviations") or [] if u]),
            "gaps_affecting_conclusion": sum(1 for g in it.get("gap_impacts") or []
                                             if isinstance(g, dict) and g.get("affects_conclusion")),
        })
    return rec


def main():
    os.makedirs(OUT, exist_ok=True)
    runs = []
    for n, prefix, short in RUNS:
        run_dir = glob.glob(os.path.join(ROOT, paths.CHECKPOINTS, prefix + "*"))[0]
        rep = report_for(prefix)
        stages = rep["stages"]
        usage = rep.get("stage_usage") or {}
        # Cost per stage from the cost estimate: it also covers stages that came from a checkpoint (run 6).
        cost_groups = group_cost((rep.get("cost_estimate") or {}).get("per_stage_usd"))
        usage_groups = {}
        for k, v in usage.items():
            g = STAGE_GROUPS.get(k, "Other")
            usage_groups.setdefault(g, {}).setdefault(k, round(v.get("cost_usd") or 0, 4))
        lit = ((stages.get("literature_papers") or {}).get("metrics")) or {}
        experiments = []
        i = 1
        while checkpoint(run_dir, f"experiment_{i}_design") is not None:
            design = checkpoint(run_dir, f"experiment_{i}_design")
            log = design.get("process_log") or []
            fails_first = [k for k, v in ((log[0].get("validation") or {}) if log else {}).items()
                           if isinstance(v, dict) and v.get("passes") is False]
            rounds, r = [], 0
            while True:
                suffix = "" if r == 0 else f"_kwaliteitsronde{r}"
                ex = checkpoint(run_dir, f"experiment_{i}_execution{suffix}")
                if ex is None:
                    break
                it = checkpoint(run_dir, f"experiment_{i}_interpretation{suffix}")
                info = stages.get(f"experiment_{i}_execution{suffix}")
                rr = round_record(ex, it, info)
                rr["round"] = r
                rounds.append(rr)
                r += 1
            experiments.append({
                "index": i,
                "origin": (stages.get(f"experiment_{i}_design") or {}).get("origin"),
                "design_rounds": design.get("rounds_needed"), "design_approved": design.get("fully_approved"),
                "design_failed_criteria_first": fails_first,
                "final_failed_criteria": [k for k, v in (design.get("final_validation") or {}).items()
                                          if isinstance(v, dict) and v.get("passes") is False],
                "rounds": rounds,
            })
            i += 1
        thesis_json = (stages.get("thesis_chapters") or {}).get("json_path")
        wc = None
        if thesis_json and os.path.exists(os.path.join(ROOT, thesis_json.replace("\\", "/"))):
            th = load(os.path.join(ROOT, thesis_json.replace("\\", "/")))
            wc = th.get("writing_checks")
            sheets = th.get("fact_sheets") or []
            wc = dict(wc or {}, facts_removed_unverifiable=sum(len(s.get("removed_facts") or []) for s in sheets),
                      facts_kept=sum(sum(len(v) for v in (s.get("facts") or {}).values()) for s in sheets))
        grading = checkpoint(run_dir, "thesis_grading") or {}
        runs.append({
            "run": n, "short": short, "topic": rep["topic"], "run_id": rep["run_id"],
            "final_status": rep.get("final_status"),
            "cost_usd_by_group": cost_groups, "cost_eur_total": (rep.get("cost_estimate") or {}).get("total_eur"),
            "cost_usd_by_call_stage": usage_groups,
            "hours_by_group": group_time(stages),
            "llm_calls_by_stage": {k: v.get("n_calls") for k, v in usage.items()},
            "tokens_total": sum(v.get("total_tokens") or 0 for v in usage.values()),
            "literature": {k: v for k, v in lit.items() if k != "seminal_works"},
            "experiments": experiments,
            "director": [{k: d.get(k) for k in ("after_experiment", "decision", "rationale")}
                         for d in rep.get("director_decisions") or []],
            "writing_checks": wc,
            "grades": {k: v.get("level") for k, v in (grading.get("applicable_criteria") or {}).items()},
            "grading_gaps": grading.get("notable_gaps"),
        })
    with open(os.path.join(OUT, "process_data.json"), "w", encoding="utf-8") as f:
        json.dump(runs, f, indent=1, ensure_ascii=False)
    print("written", os.path.join(OUT, "process_data.json"))


if __name__ == "__main__":
    main()
