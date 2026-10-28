"""E3 -- Quality-gate agreement, deel 2: menselijke labels vergelijken met de poort (28 okt 2026).

    python evaluation/gate_agreement/score_agreement.py evaluation/gate_agreement/output/<label>
                [--second-rater labels_tweede.csv]

Meet: Cohen's kappa tussen poort (aanvaardt / wijst af) en mens (valid yes / no), de verwarringsmatrix, en
hoeveel eenheden met een ernstige of kleine fout de poort toch aanvaardde. Drempel (evaluatieplan):
kappa >= 0.6, 0 ernstige fouten aanvaard, hoogstens 1 kleine. Met --second-rater ook de kappa tussen twee
mensen op de eenheden die beiden labelden. Schrijft agreement.json + agreement.md in dezelfde map."""
import argparse
import csv
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_sheets import FLAWS, SEVERE  # noqa: E402

KAPPA_MIN = 0.6
MINOR_ACCEPTED_MAX = 1


def cohen_kappa(a: list[bool], b: list[bool]) -> float | None:
    n = len(a)
    if not n:
        return None
    po = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return 1.0 if pe == 1 else round((po - pe) / (1 - pe), 3)


def read_labels(path: str) -> dict[int, dict]:
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f, delimiter=";"))
    out, problems = {}, []
    for r in rows:
        v = (r.get("valid") or "").strip().lower()
        if not v:
            continue
        if v not in ("yes", "no"):
            problems.append(f"eenheid {r['unit']}: valid='{v}' (yes/no verwacht)")
            continue
        flaw = (r.get("flaw") or "none").strip().lower() or "none"
        if flaw not in FLAWS:
            problems.append(f"eenheid {r['unit']}: onbekende flaw '{flaw}'")
        out[int(r["unit"])] = {"valid": v == "yes", "flaw": flaw,
                               "severity": (r.get("severity") or "").strip().lower(), "note": r.get("note", "")}
    if problems:
        raise SystemExit("Labels niet in orde:\n" + "\n".join(problems))
    return out


def score(folder: str, second: str | None = None) -> dict:
    with open(os.path.join(folder, "_key.json"), encoding="utf-8") as f:
        key = {u["unit"]: u for u in json.load(f)["units"]}
    human = read_labels(os.path.join(folder, "labels.csv"))
    units = sorted(u for u in human if u in key)
    gate = [key[u]["gate_accepts"] for u in units]
    hum = [human[u]["valid"] for u in units]
    matrix = {"gate_accept_human_valid": 0, "gate_accept_human_invalid": 0,
              "gate_reject_human_valid": 0, "gate_reject_human_invalid": 0}
    for g, h in zip(gate, hum):
        matrix[f"gate_{'accept' if g else 'reject'}_human_{'valid' if h else 'invalid'}"] += 1

    def is_severe(l):
        return l["flaw"] in SEVERE or l["severity"] == "severe"

    false_accepts = [{"unit": u, "flaw": human[u]["flaw"], "severe": is_severe(human[u]), "note": human[u]["note"],
                      "exec_path": key[u]["exec_path"]}
                     for u in units if key[u]["gate_accepts"] and not human[u]["valid"]]
    severe = sum(f["severe"] for f in false_accepts)
    minor = len(false_accepts) - severe
    kappa = cohen_kappa(gate, hum)
    result = {"labelled": len(units), "of": len(key), "kappa_gate_human": kappa, "matrix": matrix,
              "false_accepts": false_accepts, "severe_accepted": severe, "minor_accepted": minor,
              "false_rejects": [u for u in units if not key[u]["gate_accepts"] and human[u]["valid"]],
              "pass": {"kappa": kappa is not None and kappa >= KAPPA_MIN, "severe_accepted": severe == 0,
                       "minor_accepted": minor <= MINOR_ACCEPTED_MAX}}
    if second:
        other = read_labels(second)
        both = sorted(set(other) & set(human))
        result["kappa_human_human"] = cohen_kappa([human[u]["valid"] for u in both], [other[u]["valid"] for u in both])
        result["second_rater_units"] = len(both)
    return result


def render(result: dict) -> str:
    m = result["matrix"]
    lines = ["# Quality-gate agreement (E3)", "",
             f"Gelabeld: {result['labelled']} van {result['of']} eenheden.", "",
             "| | Mens: valid | Mens: niet valid |", "| --- | --- | --- |",
             f"| Poort aanvaardt | {m['gate_accept_human_valid']} | {m['gate_accept_human_invalid']} |",
             f"| Poort wijst af | {m['gate_reject_human_valid']} | {m['gate_reject_human_invalid']} |", "",
             f"Cohen's kappa (poort vs. mens): **{result['kappa_gate_human']}** (drempel >= {KAPPA_MIN})", "",
             f"Ten onrechte aanvaard: {result['severe_accepted']} ernstig (drempel 0), {result['minor_accepted']} klein "
             f"(drempel <= {MINOR_ACCEPTED_MAX}).", ""]
    if "kappa_human_human" in result:
        lines += [f"Kappa tussen twee mensen ({result['second_rater_units']} eenheden): {result['kappa_human_human']}", ""]
    lines += [f"- eenheid {f['unit']}: {f['flaw']}{' (ernstig)' if f['severe'] else ''} -- {f['note']}"
              for f in result["false_accepts"]]
    lines += ["", f"Drempels gehaald: {result['pass']}"]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--second-rater")
    args = ap.parse_args()
    result = score(args.folder, args.second_rater)
    with open(os.path.join(args.folder, "agreement.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, indent=1, ensure_ascii=False)
    text = render(result)
    with open(os.path.join(args.folder, "agreement.md"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
