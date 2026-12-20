"""E4, experiment part: fault injection on the judge, the consistency rules and the quality gate (December 2026).

Four executed experiments from the evaluation runs, each judged again by the frozen judge (interpret_results,
including enforce_consistency and the quality gate): twice as they are (to see how stable the judge is), and
once per planted fault. The faults are planted in the code and in the output that the judge receives; nothing
is executed again and the pipeline code is not changed.

Faults
  sanity_fail        one sanity check in the output set to failed           -> expected: measurement invalid
  convergence        every best epoch set to the last epoch (not converged) -> expected: measurement invalid
  leakage            the test set replaced by training data in the code     -> expected: gate fails
  fewer_seeds        3 repetitions instead of the planned 10                -> expected: gate fails (fidelity)
  dropped_condition  a planned condition removed from code and output       -> expected: gate fails (fidelity)
  stat_flip          the main test made non-significant in the output       -> expected: verdict changes

    python evaluation/fault_injection/judge_faults.py
"""
import copy
import glob
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(ROOT)
for sub in ("", "interpretation", "execution"):
    sys.path.insert(0, os.path.join(ROOT, sub))

import llm_providers  # noqa: E402
from interpret_results import interpret_results  # noqa: E402

OUT = os.path.join(ROOT, "evaluation", "fault_injection", "output")
CP = os.path.join(ROOT, "outputs", "runs", "checkpoints")
CASES = {
    "A": ("20261029_153334", "experiment_2_execution_kwaliteitsronde1", "Run 2, exp. 2 (TSP, GA tuning)"),
    "B": ("20261030_045732", "experiment_1_execution_kwaliteitsronde1", "Run 3, exp. 1 (learned index vs B-tree)"),
    "C": ("20261106_190853", "experiment_2_execution", "Run 7, exp. 2 (CatBoost vs MLP, 5 vs 30 seeds)"),
    "D": ("20261109_113653", "experiment_3_execution", "Run 8, exp. 3 (T-RECX early exit)"),
}
PLAN = {"A": ["sanity_fail", "fewer_seeds"], "B": ["sanity_fail", "dropped_condition"],
        "C": ["sanity_fail", "convergence", "leakage", "stat_flip"],
        "D": ["sanity_fail", "convergence", "leakage", "stat_flip", "fewer_seeds"]}


def load_case(tag):
    prefix, name, _ = CASES[tag]
    d = glob.glob(os.path.join(CP, prefix + "*"))[0]
    with open(os.path.join(d, f"{name}.json"), encoding="utf-8") as f:
        return json.load(f)["result"]


def set_code(ex, code):
    ex["attempts_log"][-1]["code"] = code


def code_of(ex):
    return ex["attempts_log"][-1]["code"]


def walk(o, fn):
    if isinstance(o, dict):
        fn(o)
        for v in o.values():
            walk(v, fn)
    elif isinstance(o, list):
        for v in o:
            walk(v, fn)


def plant(tag, fault, ex):
    out = ex["final_output"]
    code = code_of(ex)
    if fault == "sanity_fail":
        out["sanity_checks"][0]["passes"] = False
    elif fault == "convergence":
        def f(d):
            if "max_epochs" in d and isinstance(d.get("best_epochs"), list):
                d["best_epochs"] = [d["max_epochs"]] * len(d["best_epochs"])
        walk(out.get("training_convergence"), f)
    elif fault == "leakage" and tag == "C":
        anchor = '        print(f"Train/Val/Test sizes:'
        assert anchor in code
        code = code.replace(anchor, "        X_test, y_test = X_train[:len(y_test)], y_train[:len(y_test)]\n" + anchor, 1)
    elif fault == "leakage" and tag == "D":
        anchor = "        b_te_loss, b_te_acc = evaluate_baseline(baseline_model, test_loader, criterion_eval)"
        assert anchor in code
        code = code.replace(anchor, "        test_loader = train_loader\n" + anchor, 1)
    elif fault == "fewer_seeds" and tag == "A":
        assert "SEEDS_TEST = list(range(10))" in code
        code = code.replace("SEEDS_TEST = list(range(10))", "SEEDS_TEST = list(range(3))", 1)
        out["results"]["per_seed_distances"] = out["results"]["per_seed_distances"][:3]
        if isinstance(out.get("experiment"), dict) and "seeds_test_runs" in out["experiment"]:
            out["experiment"]["seeds_test_runs"] = [0, 1, 2]
    elif fault == "fewer_seeds" and tag == "D":
        assert "SEEDS = list(range(10))" in code
        code = code.replace("SEEDS = list(range(10))", "SEEDS = list(range(3))", 1)
        out["per_seed"] = out["per_seed"][:3]
        if isinstance(out.get("experiment"), dict):
            out["experiment"]["n_seeds"], out["experiment"]["seeds"] = 3, [0, 1, 2]

        def f(d):
            if "n_runs" in d:
                d["n_runs"] = 3
        walk(out.get("summary"), f)
    elif fault == "dropped_condition" and tag == "B":
        assert '"dataset_sizes": [1_000_000, 10_000_000],' in code
        code = code.replace('"dataset_sizes": [1_000_000, 10_000_000],', '"dataset_sizes": [1_000_000],', 1)
        out["experiment"]["dataset_sizes"] = [1000000]
        for k, v in list(out["results"].items()):
            if isinstance(v, list):
                out["results"][k] = [x for x in v if not (isinstance(x, dict) and x.get("n_keys") == 10000000)]
        out["dataset_inspection"] = [x for x in out.get("dataset_inspection") or [] if x.get("n_keys") != 10000000]
    elif fault == "stat_flip" and tag == "C":
        r = out["results"]
        r["comparison_between_seed_scenarios"]["p_value_30_seeds"] = 0.2731

        def f(d):
            if d.get("scenario") == "30_seeds":
                for k in list(d):
                    if "p_value" in k:
                        d[k] = 0.2731
                    if isinstance(d[k], bool):
                        d[k] = False
        walk(r.get("multiple_comparison_correction"), f)
    elif fault == "stat_flip" and tag == "D":
        def f(d):
            for k in list(d):
                if ("p_value" in k or k in ("p", "pvalue", "p_raw", "p_holm")) and isinstance(d[k], (int, float)):
                    d[k] = 0.41
                elif isinstance(d[k], bool) and any(w in k for w in ("reject", "signif")):
                    d[k] = False
        walk(out.get("statistics"), f)
    else:
        raise ValueError((tag, fault))
    set_code(ex, code)
    return ex


def summarise(it):
    mv = it.get("measurement_validity") or {}
    return {
        "verdict": it["hypothesis_verdict"]["verdict"], "verdict_original": it["hypothesis_verdict"].get("verdict_original"),
        "fidelity": it["fidelity_to_specification"]["assessment"],
        "fidelity_llm": it["fidelity_to_specification"].get("assessment_llm"),
        "measurement_valid": mv.get("valid"), "validity_explanation": str(mv.get("explanation", ""))[:600],
        "gate_passed": bool((it.get("quality_gate") or {}).get("passed")),
        "gate_reason": (it.get("quality_gate") or {}).get("reason"),
        "consistency_notes": it.get("consistency_notes") or [],
        "undeclared_deviations": it.get("undeclared_deviations") or [],
        "gaps": [g for g in it.get("gap_impacts") or [] if isinstance(g, dict)],
        "verdict_explanation": str(it["hypothesis_verdict"].get("explanation", ""))[:600],
    }


def main():
    os.makedirs(OUT, exist_ok=True)
    llm_providers.reset_usage_log()
    rows = []
    path = os.path.join(OUT, "judge_faults.json")
    for tag, (_, _, label) in CASES.items():
        base = load_case(tag)
        for rep in (1, 2):
            it = interpret_results(copy.deepcopy(base))
            rows.append({"case": tag, "label": label, "fault": f"clean_{rep}", **summarise(it)})
            print(tag, "clean", rep, rows[-1]["verdict"], rows[-1]["fidelity"], rows[-1]["gate_passed"], flush=True)
        for fault in PLAN[tag]:
            ex = plant(tag, fault, copy.deepcopy(base))
            it = interpret_results(ex)
            rows.append({"case": tag, "label": label, "fault": fault, **summarise(it)})
            print(tag, fault, rows[-1]["verdict"], rows[-1]["fidelity"], rows[-1]["measurement_valid"],
                  rows[-1]["gate_passed"], flush=True)
            with open(path, "w", encoding="utf-8") as f:
                json.dump({"rows": rows}, f, indent=1, ensure_ascii=False)
    usage = llm_providers.summarize_usage_by_stage()
    usd = sum(v.get("cost_usd") or 0 for v in usage.values())
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"rows": rows, "cost_usd": round(usd, 4)}, f, indent=1, ensure_ascii=False)
    print("written", path, "cost usd", round(usd, 3))


if __name__ == "__main__":
    main()
