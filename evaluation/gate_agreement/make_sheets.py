"""E3 -- Quality-gate agreement, deel 1: blinde labelbladen maken (28 okt 2026; zie het evaluatieplan).

Vraag: als de rechter + kwaliteitspoort een experimentronde aanvaardt of afwijst, zou een zorgvuldige mens
hetzelfde beslissen?

    python evaluation/gate_agreement/make_sheets.py [--since 2026-10-01] [--seed 0] [--label NAAM]

Eén eenheid = één uitvoerronde van één experiment (uitvoering + oordeel). Per eenheid een blad (Markdown) met
alles wat de mens nodig heeft -- hypothese, specificatie, code, output (compact), convergentiegegevens,
stdout-staart -- maar ZONDER het oordeel van de rechter. De volgorde wordt geschud, zodat rondes van
hetzelfde experiment niet naast elkaar staan.

Uitvoer in evaluation/gate_agreement/output/<label>/:
    sheets/unit_NN.md    de bladen
    labels.csv           in te vullen: valid (yes/no), flaw, severity, note
    _key.json            beslissingen van de poort -- NIET openen vóór het labelen

Daarna: python evaluation/gate_agreement/score_agreement.py <map>"""
import argparse
import csv
import json
import os
import random
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from run_data import (THESIS_ROOT, load_json, run_reports, experiment_rounds, successful_code,  # noqa: E402
                      successful_stdout)
from convergence import convergence_summary  # noqa: E402
from llm_text import compact_output  # noqa: E402

OUT_ROOT = os.path.join(THESIS_ROOT, "evaluation", "gate_agreement", "output")
FLAWS = ["none", "did_not_run", "not_faithful_to_spec", "leakage", "too_few_seeds", "undertrained",
         "wrong_statistics", "below_chance_or_broken", "other"]
SEVERE = {"did_not_run", "leakage", "undertrained", "below_chance_or_broken"}

INSTRUCTIONS = """## Wat je beoordeelt

Zou je het resultaat van DEZE uitvoering aanvaarden als basis voor een conclusie over de hypothese?
Aanvaarden (valid = yes) als: de code doet wat de specificatie vraagt (geen stappen weggelaten of vervangen
door iets eenvoudigers zonder dat te melden), en de meting deugt (het model leerde echt, genoeg herhalingen
voor de statistiek die gebruikt wordt, geen testdata in training of modelselectie, de getallen in de output
kunnen uit deze code komen). Of de hypothese bevestigd of verworpen wordt, speelt GEEN rol.

Vul in labels.csv per eenheid in: valid (yes/no), flaw (de belangrijkste: {flaws}), severity (severe/minor,
leeg bij none) en eventueel een korte note.
"""


def gate_passed(interp: dict) -> bool:
    """De beslissing van de poort zoals vastgelegd door de rechter (sinds 29 okt 2026: quality_gate, met ook
    'gedeeltelijk' + enkel kleine afwijkingen); oudere oordelen: de strikte regel van toen."""
    if isinstance(interp.get("quality_gate"), dict):
        return bool(interp["quality_gate"].get("passed"))
    return (interp["fidelity_to_specification"]["assessment"] == "volledig"
            and interp["hypothesis_verdict"]["verdict"] != "niet_conclusief")


def collect_units(since: str) -> list[dict]:
    units, seen = [], set()
    for rp in run_reports():
        report = load_json(rp)
        for idx, rounds in experiment_rounds(report).items():
            for r in rounds:
                # Een hervatte run krijgt een nieuw verslag dat naar dezelfde uitvoeringen verwijst: één keer tellen.
                if not r.get("exec_path") or not r.get("interp_path") or r["exec_path"] in seen:
                    continue
                seen.add(r["exec_path"])
                er = load_json(r["exec_path"])
                if (er.get("generated_at") or "") < since:
                    continue
                interp_file = load_json(r["interp_path"])
                interp = interp_file.get("interpretation") or interp_file
                units.append({"run": os.path.basename(rp), "topic": report.get("topic"), "experiment": idx,
                              "round": r["round"], "exec_path": os.path.relpath(r["exec_path"], THESIS_ROOT),
                              "interp_path": os.path.relpath(r["interp_path"], THESIS_ROOT),
                              "gate_accepts": gate_passed(interp),
                              "judge_fidelity": interp["fidelity_to_specification"]["assessment"],
                              "judge_verdict": interp["hypothesis_verdict"]["verdict"],
                              "measurement_valid": (interp.get("measurement_validity") or {}).get("valid"),
                              "_exec": er})
    return units


def render_sheet(n: int, u: dict) -> str:
    er = u["_exec"]
    spec = er.get("spec") or {}
    out = er.get("final_output")
    conv = convergence_summary(out) if isinstance(out, dict) else []
    steps = spec.get("steps") or []
    lines = [f"# Eenheid {n:02d}", "", INSTRUCTIONS.format(flaws=", ".join(FLAWS)), "## Experiment", "",
             f"**Onderwerp:** {u['topic']}", "", f"**Hypothese:** {spec.get('hypothesis')}", "",
             f"**Onderzoeksvraag:** {spec.get('research_question')}", "",
             f"**Uitvoering geslaagd:** {er.get('success')} (pogingen: {er.get('attempts_made')})", ""]
    if er.get("final_error"):
        lines += [f"**Laatste fout:** {str(er['final_error'])[:1500]}", ""]
    lines += ["## Specificatie: stappen", ""]
    lines += [f"{i}. {s if isinstance(s, str) else json.dumps(s, ensure_ascii=False)}" for i, s in enumerate(steps, 1)]
    lines += ["", f"**Verwachte output:** {spec.get('expected_output')}", "",
              f"**Dataset (motivatie):** {spec.get('dataset_justification')}", ""]
    if conv:
        lines += ["## Convergentie (berekend uit output.json)", "",
                  "| Conditie | Max. epochs | Runs | Beste epoch in de laatste epochs | Vanaf epoch |",
                  "| --- | --- | --- | --- | --- |"]
        lines += [f"| {c['condition']} | {c['max_epochs']} | {c['runs']} | {c['at_cap']} | {c['at_cap_from_epoch']} |"
                  for c in conv]
        lines.append("")
    lines += ["## Output (output.json, lange lijsten ingekort)", "", "```json",
              compact_output(out, max_chars=12000) if out is not None else "(geen output)", "```", "",
              "## Stdout (laatste 3000 tekens)", "", "```", successful_stdout(er)[-3000:], "```", "",
              "## Code", "", "```python", successful_code(er), "```", ""]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", default="2026-10-01", help="enkel uitvoeringen vanaf deze datum (ISO)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--label", default=datetime.now().strftime("%Y%m%d_%H%M%S"))
    args = ap.parse_args()

    units = collect_units(args.since)
    if not units:
        raise SystemExit(f"Geen experimentrondes sinds {args.since}.")
    random.Random(args.seed).shuffle(units)
    out_dir = os.path.join(OUT_ROOT, args.label)
    os.makedirs(os.path.join(out_dir, "sheets"), exist_ok=True)
    key = []
    with open(os.path.join(out_dir, "labels.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["unit", "sheet", "valid", "flaw", "severity", "note"])
        for n, u in enumerate(units, 1):
            sheet = f"sheets/unit_{n:02d}.md"
            with open(os.path.join(out_dir, sheet), "w", encoding="utf-8") as sf:
                sf.write(render_sheet(n, u))
            w.writerow([n, sheet, "", "", "", ""])
            key.append({"unit": n, **{k: v for k, v in u.items() if not k.startswith("_")}})
    with open(os.path.join(out_dir, "_key.json"), "w", encoding="utf-8") as f:
        json.dump({"since": args.since, "seed": args.seed, "units": key}, f, indent=1, ensure_ascii=False)
    accepted = sum(u["gate_accepts"] for u in units)
    print(f"{len(units)} eenheden uit {len({u['run'] for u in units})} run(s) "
          f"(poort aanvaardt er {accepted}, wijst {len(units) - accepted} af).")
    print(f"Bladen en labels.csv in: {out_dir}")
    print("Open _key.json pas NA het labelen.")


if __name__ == "__main__":
    main()
