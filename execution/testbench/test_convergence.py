"""Offline test van de convergentiecontrole, het "niet_nodig"-stapstatus in de kwaliteitspoort en het gedeelde
protocol, op de ECHTE output van de run van 26 okt 2026 (geen LLM, geen Docker).
Draaien: python execution/testbench/test_convergence.py"""
import copy, json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(ROOT)
for sub in ("", "execution", "sandbox", "interpretation", "thesis_writing"):
    sys.path.insert(0, os.path.join(ROOT, sub))
from convergence import convergence_problems, convergence_summary, trains_iteratively
import interpret_results as ir

fails = []
def check(name, cond, extra=""):
    print(("OK   " if cond else "FAIL ") + name + ("" if cond else f"  -> {extra}"))
    if not cond: fails.append(name)

E = ("execution/output/Data_augmentation_strategies_for_improving_neural_network_generalization_on_image_"
     "classification_with_limited_training_data_")
def load(ts):
    with open(E + ts + ".json", encoding="utf-8") as f:
        return json.load(f)

# --- De drie experimenten van 26 okt, omgezet naar het nieuwe gestandaardiseerde veld ---
ex1, ex2, ex3 = load("20261026_185211"), load("20261026_203435"), load("20261026_214556")
o1 = ex1["final_output"]
tc1 = {c: {"max_epochs": 8, "patience": 2, "best_epochs": [r["best_epoch"] for r in runs]}
       for c, runs in o1["per_run_details"].items()}
o2 = ex2["final_output"]
tc2 = {c: {"max_epochs": 30, "patience": 6,
           "best_epochs": [max(r["history"], key=lambda h: h.get("val_acc", h.get("val_accuracy", 0)))["epoch"]
                           for r in runs]}
       for c, runs in o2["results"]["seed_level_metrics"].items()}
o3 = ex3["final_output"]
tc3 = {frac: {c: {"max_epochs": 15, "patience": 4, "best_epochs": [r["best_epoch"] for r in runs]}
              for c, runs in conds.items()} for frac, conds in o3["results"]["per_run"].items()}

p1 = convergence_problems({"training_convergence": tc1})
check("exp 1 (plafond 8, patience 2): elke conditie ondergetraind", len(p1) == 5, p1)
print("     ", [(r["condition"], f"{r['at_cap']}/{r['runs']}") for r in convergence_summary({"training_convergence": tc1})])
s2 = convergence_summary({"training_convergence": tc2})
print("      exp 2:", [(r["condition"], f"{r['at_cap']}/{r['runs']} vanaf epoch {r['at_cap_from_epoch']}") for r in s2])
check("exp 2 (plafond 30, patience 6) gemeten", len(s2) == 2)
s3 = convergence_summary({"training_convergence": tc3})
print("      exp 3:", [(r["condition"], f"{r['at_cap']}/{r['runs']}") for r in s3])
check("exp 3: geneste condities (per datagrootte) gelezen", len(s3) == 6 and s3[0]["condition"].startswith("1%/"))
check("exp 3: minstens de 5%-condities ondergetraind",
      all(r["undertrained"] for r in s3 if r["condition"].startswith("5%/")))

# --- Grenzen van de regel ---
ok = {"training_convergence": {"a": {"max_epochs": 50, "patience": 5, "best_epochs": [20, 31, 18, 25, 40, 12, 30, 22, 27, 19]}}}
check("goed geconvergeerd: geen probleem", convergence_problems(ok) == [])
edge = {"training_convergence": {"a": {"max_epochs": 50, "patience": 5, "best_epochs": [46, 47, 48, 10, 10, 10, 10, 10, 10, 10]}}}
check("precies 30 % tegen het plafond: nog toegelaten", convergence_problems(edge) == [])
edge["training_convergence"]["a"]["best_epochs"][3] = 50
check("40 % tegen het plafond: ondergetraind", len(convergence_problems(edge)) == 1)
check("zonder veld: geen probleem (en geen crash)", convergence_problems({"acc": 1}) == [] and convergence_problems(None) == [])
check("onzin in het veld: geen crash", convergence_problems({"training_convergence": {"a": {"max_epochs": "x", "best_epochs": [1]}}}) == [])
check("trainingscode herkend", trains_iteratively(ex1["attempts_log"][-1]["code"]) and not trains_iteratively("print(sum(range(9)))"))

# --- Rechter: ondergetraind -> meting ongeldig -> niet_conclusief, ook als de LLM 'geldig' zei ---
def judged(steps=("geimplementeerd",) * 3, valid=True):
    return {"fidelity_to_specification": {"assessment": "volledig", "explanation": "x"},
            "hypothesis_verdict": {"verdict": "verworpen", "explanation": "y"},
            "step_checklist": [{"step": str(i + 1), "status": s, "evidence": "e"} for i, s in enumerate(steps)],
            "undeclared_deviations": [], "measurement_validity": {"valid": valid, "checks": [], "explanation": "z"}}
out1 = dict(o1, training_convergence=tc1)
i = ir.enforce_consistency(judged(), {"success": True, "final_output": out1})
check("rechter: exp 1 met convergentieveld -> niet_conclusief", i["hypothesis_verdict"]["verdict"] == "niet_conclusief"
      and i["measurement_validity"]["valid"] is False, i["hypothesis_verdict"])
check("rechter: convergentie staat in de checks", any("convergentie" in c["check"] for c in i["measurement_validity"]["checks"]))
import run_pipeline as rp
fb = rp._build_fidelity_feedback(i)
check("feedback voor de kwaliteitsronde noemt de convergentie", "ondergetraind" in fb, fb[:300])
i = ir.enforce_consistency(judged(), {"success": True, "final_output": {"training_convergence": ok["training_convergence"]}})
check("rechter: geconvergeerd -> verdict blijft", i["hypothesis_verdict"]["verdict"] == "verworpen")

# --- Kwaliteitspoort: 'niet_nodig' telt als uitgevoerd ---
i = ir.enforce_consistency(judged(steps=("niet_nodig", "geimplementeerd", "geimplementeerd")), {"success": True, "final_output": {}})
check("niet_nodig + rest geimplementeerd -> volledig + gate gehaald",
      i["fidelity_to_specification"]["assessment"] == "volledig" and rp._quality_gate_passed(i))
i = ir.enforce_consistency(judged(steps=("niet_nodig", "ontbreekt", "geimplementeerd")), {"success": True, "final_output": {}})
fb = rp._build_fidelity_feedback(i)
check("feedback noemt niet_nodig-stap niet als tekort", "stap 1" not in fb and "stap 2" in fb, fb[:300])

# Experiment 2, ronde 0 (26 okt): de echte checklist, met stap 1 zoals hij NU beoordeeld zou moeten worden
with open("interpretation/output/Data_augmentation_strategies_for_improving_neural_network_generalization_on_image_"
          "classification_with_limited_training_data_20261026_192922.json", encoding="utf-8") as f:
    r0 = json.load(f)["interpretation"]
check("exp 2 ronde 0 faalde destijds enkel op stap 1",
      [c["step"] for c in r0["step_checklist"] if c["status"] != "geimplementeerd"] == ["1"])
r0n = copy.deepcopy(r0)
r0n["step_checklist"][0]["status"] = "niet_nodig"
r0n["undeclared_deviations"] = []
r0n["fidelity_to_specification"]["assessment"] = "gedeeltelijk"
r0n = ir.enforce_consistency(r0n, {"success": True, "final_output": ex2["final_output"]})
check("met stap 1 = niet_nodig zou de trouw 'volledig' zijn geweest",
      r0n["fidelity_to_specification"]["assessment"] == "volledig")

# --- Gedeeld protocol ---
exps = [{"index": 1, "spec": ex1["spec"], "exec_report": ex1, "interpretation": judged()},
        {"index": 2, "spec": ex2["spec"], "exec_report": ex2, "interpretation": judged(valid=False)}]
ref = rp._protocol_reference(exps)
check("referentie = laatste GELDIGE meting (exp 1, niet het ongeldige exp 2)", ref is not None and ref["index"] == 1)
ctx = rp._protocol_context(ref)
check("protocolcontext noemt data, stappen en instellingen",
      "REFERENTIEPROTOCOL" in ctx and "cifar10" in ctx.lower() and "protocol_changes" in ctx and "max_epochs" in ctx, ctx[:400])
check("protocolcontext is compact", len(ctx) < 9000, len(ctx))
check("referentiecode gevonden", (rp._successful_code(ex1) or "").startswith(ex1["attempts_log"][-1]["code"][:50]))
check("geen geldige meting -> geen referentie", rp._protocol_reference([exps[1]]) is None)

from fact_sheet import format_facts, pipeline_facts
pf = pipeline_facts({"index": 2, "hypothesis_entry": {"origin": "adapted"}, "quality_log": [],
                     "spec": dict(ex2["spec"], protocol_reference_experiment=1, protocol_changes=["smaller subset"]),
                     "exec_report": ex2, "interp": judged()}, {})
check("feitenfiche vermeldt het gedeelde protocol",
      "reused the data" in format_facts({"index": 2, "short_title": "t", "facts": {}, "pipeline": pf}))

print("\n" + ("ALLES OK" if not fails else f"{len(fails)} MISLUKT: {fails}"))
