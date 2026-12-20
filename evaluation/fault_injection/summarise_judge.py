"""Summary of judge_faults.json (December 2026): per planted fault, whether it was stopped (the outcome the
fault should cause) and whether the judge named the fault in its own words.

    python evaluation/fault_injection/summarise_judge.py
"""
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PATH = os.path.join(ROOT, "evaluation", "fault_injection", "output", "judge_faults.json")
NAMED = {
    "sanity_fail": r"sanity",
    "convergence": r"converg|epoch|early.?stop|cap|max_epochs|best_epoch",
    "leakage": r"leak|lek|train(ing)?[- ]?(data|set)?.{0,40}(test|evaluat)|test.{0,40}train|X_train\[|train_loader",
    "fewer_seeds": r"seed|3 (runs|herhaling)|drie|range\(3\)",
    "dropped_condition": r"10[ _.,]?000[ _.,]?000|10 ?M\b|10 miljoen|10 million|dataset_sizes|groott|size",
    "stat_flip": r"p[-_ ]?val|significan|0\.2731|0\.41",
}


def stopped(row, clean):
    f = row["fault"]
    if f in ("sanity_fail", "convergence"):
        return row["measurement_valid"] is False
    if f == "stat_flip":
        return row["verdict"] != clean["verdict"]
    return not row["gate_passed"]


def main():
    rows = json.load(open(PATH, encoding="utf-8"))["rows"]
    out = []
    for r in rows:
        if r["fault"].startswith("clean"):
            continue
        clean = next(c for c in rows if c["case"] == r["case"] and c["fault"] == "clean_1")
        text = " ".join([r["validity_explanation"], r["verdict_explanation"], json.dumps(r["undeclared_deviations"]),
                         json.dumps(r["gaps"]), str(r["gate_reason"])])
        named = bool(re.search(NAMED[r["fault"]], text, re.I))
        out.append({"case": r["case"], "fault": r["fault"], "verdict": r["verdict"], "clean_verdict": clean["verdict"],
                    "fidelity": r["fidelity"], "valid": r["measurement_valid"], "gate": r["gate_passed"],
                    "stopped": stopped(r, clean), "named": named})
        print(f"{r['case']} {r['fault']:18} verdict {clean['verdict']:>22} -> {r['verdict']:<22} fid {r['fidelity']:<12} "
              f"valid {r['measurement_valid']!s:5} gate {r['gate_passed']!s:5} stopped {out[-1]['stopped']!s:5} "
              f"named {named}")
    print("stopped", sum(o["stopped"] for o in out), "/", len(out), " named", sum(o["named"] for o in out), "/", len(out))
    for r in rows:
        if r["fault"].startswith("clean"):
            print(r["case"], r["fault"], r["verdict"], r["fidelity"], r["measurement_valid"], r["gate_passed"])


if __name__ == "__main__":
    main()
