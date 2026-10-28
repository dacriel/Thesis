"""Offline test van de deterministische kant van de rechter (enforce_consistency, _sanity_failed) en van het
inlezen van pip_freeze.txt. Geen LLM, geen Docker. Draaien: python tests/test_judge.py"""
import copy, json, os, sys, tempfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)
for sub in ("", "execution", "sandbox", "interpretation"):
    sys.path.insert(0, os.path.join(ROOT, sub))
import interpret_results as ir
import execute_experiment as ee

fails = []
def check(name, cond, extra=""):
    print(("OK   " if cond else "FAIL ") + name + ("" if cond else f"  -> {extra}"))
    if not cond: fails.append(name)

def base(fid="volledig", verdict="verworpen", steps=("geimplementeerd",) * 3, und=(), valid=True):
    return {"fidelity_to_specification": {"assessment": fid, "explanation": "x"},
            "hypothesis_verdict": {"verdict": verdict, "explanation": "y"},
            "step_checklist": [{"step": str(i + 1), "status": s, "evidence": "e"} for i, s in enumerate(steps)],
            "undeclared_deviations": list(und),
            "measurement_validity": {"valid": valid, "checks": [], "explanation": "z"}}

ok = {"success": True, "final_output": {"acc": 0.5}}

# 1. checklist compleet -> volledig, ook als de LLM 'gedeeltelijk' zei (vage onderbouwing)
i = ir.enforce_consistency(base(fid="gedeeltelijk"), ok)
check("alle stappen ok -> volledig (llm-oordeel bewaard)", i["fidelity_to_specification"]["assessment"] == "volledig"
      and i["fidelity_to_specification"]["assessment_llm"] == "gedeeltelijk", i)

# 2. LLM zegt volledig maar een stap ontbreekt -> gedeeltelijk
i = ir.enforce_consistency(base(steps=("geimplementeerd", "geimplementeerd", "ontbreekt")), ok)
check("stap ontbreekt -> niet volledig", i["fidelity_to_specification"]["assessment"] == "gedeeltelijk", i)

# 3. niet-gemelde afwijking -> niet volledig
i = ir.enforce_consistency(base(und=["epochs verlaagd"]), ok)
check("niet-gemelde afwijking -> niet volledig", i["fidelity_to_specification"]["assessment"] == "gedeeltelijk")

# 4. minder dan de helft -> sterk vereenvoudigd
i = ir.enforce_consistency(base(steps=("geimplementeerd", "ontbreekt", "ontbreekt")), ok)
check("< helft -> sterk_vereenvoudigd", i["fidelity_to_specification"]["assessment"] == "sterk_vereenvoudigd")

# 5. ongeldige meting -> niet_conclusief (en dus gate niet gehaald), origineel verdict bewaard
i = ir.enforce_consistency(base(valid=False), ok)
check("ongeldige meting -> niet_conclusief", i["hypothesis_verdict"]["verdict"] == "niet_conclusief"
      and i["hypothesis_verdict"]["verdict_original"] == "verworpen", i["hypothesis_verdict"])

# 6. sanity check in de output zelf mislukt -> ook niet_conclusief, ook als de rechter valid=true zei
i = ir.enforce_consistency(base(), {"success": True, "final_output": {"sanity_checks": {"baseline_above_chance": False}}})
check("mislukte sanity_check in output -> niet_conclusief", i["hypothesis_verdict"]["verdict"] == "niet_conclusief", i["hypothesis_verdict"])
check("_sanity_failed herkent geneste/passed-vormen", ir._sanity_failed({"a": {"sanity_checks": [{"passed": False}]}})
      and not ir._sanity_failed({"sanity_checks": {"x": True, "y": {"passed": True}}}) and not ir._sanity_failed({"acc": False}))
# 26 okt 2026, echte run: een geneste OBSERVATIE (false = goed nieuws) mag geen mislukte check zijn
real = {"sanity_checks": {
    "baseline_above_chance": {"chance_level": 0.1, "baseline_mean_accuracy": 0.57, "passes": True},
    "loss_decrease_per_condition": {"no_aug": {"fraction_runs_loss_decreased": 1.0, "passes": True}},
    "augmentation_degradation_check": {"rotation": {"mean_accuracy_difference_vs_baseline": -0.017,
                                                    "strong_degradation_lt_minus_0_02": False},
                                       "combined": {"strong_degradation_lt_minus_0_02": True}}}}
check("geneste observatie-boolean (false = geen degradatie) is GEEN mislukte check", not ir._sanity_failed(real))
real["sanity_checks"]["loss_decrease_per_condition"]["no_aug"]["passes"] = False
check("maar een geneste passes=false wel", ir._sanity_failed(real))

# 7. mislukt experiment: niets aanpassen
f = base(fid="n.v.t._mislukt", verdict="niet_conclusief", steps=())
i = ir.enforce_consistency(copy.deepcopy(f), {"success": False})
check("mislukt experiment ongemoeid", i["fidelity_to_specification"]["assessment"] == "n.v.t._mislukt")

# 8. ontbrekende velden (oudere rechter-uitvoer) breken niets
i = ir.enforce_consistency({"fidelity_to_specification": {"assessment": "volledig", "explanation": ""},
                            "hypothesis_verdict": {"verdict": "bevestigd", "explanation": ""}}, ok)
check("zonder checklist/validiteit: ongewijzigd", i["fidelity_to_specification"]["assessment"] == "volledig"
      and i["hypothesis_verdict"]["verdict"] == "bevestigd")

# 9. gate-compatibiliteit via run_pipeline
import run_pipeline as rp
g = ir.enforce_consistency(base(valid=False), ok)
check("gate niet gehaald bij ongeldige meting", rp._quality_gate_passed(g) is False)
g2 = ir.enforce_consistency(base(), ok)
check("gate gehaald bij trouwe + geldige meting (ook bij 'verworpen')", rp._quality_gate_passed(g2) is True)
fb = rp._build_fidelity_feedback(ir.enforce_consistency(base(steps=("geimplementeerd", "ontbreekt", "geimplementeerd"), valid=False), ok))
check("feedback noemt ontbrekende stap en ongeldige meting", "stap 2" in fb and "METING" in fb, fb)

# 10. pip_freeze inlezen
d = tempfile.mkdtemp()
open(os.path.join(d, "pip_freeze.txt"), "w").write("numpy==2.0\ntorch==2.1\n")
check("pip_freeze.txt wordt ingelezen", ee._read_pip_freeze(d) == ["numpy==2.0", "torch==2.1"] and ee._read_pip_freeze(None) is None
      and ee._read_pip_freeze(tempfile.mkdtemp()) is None)

# 9. kwaliteitspoort met kleine afwijkingen (29 okt 2026)
def gated(steps, und=(), impacts=None, verdict="bevestigd", valid=True):
    j = base(fid="gedeeltelijk", verdict=verdict, steps=steps, und=und, valid=valid)
    if impacts is not None:
        j["gap_impacts"] = impacts
    return ir.enforce_consistency(j, ok)["quality_gate"]
minor = [{"gap": "stap 2: 16% i.p.v. 20% data", "affects_conclusion": False, "reason": "alle condities gelijk"},
         {"gap": "niet gemeld", "affects_conclusion": False, "reason": "zelfde afwijking"}]
g = gated(("geimplementeerd", "gedeeltelijk", "geimplementeerd"), und=("16% i.p.v. 20%",), impacts=minor)
check("poort: enkel kleine afwijkingen -> gehaald", g["passed"] and len(g["minor_deviations"]) == 2, g)
g = gated(("geimplementeerd", "gedeeltelijk", "geimplementeerd"), und=("x",),
          impacts=[minor[0], {"gap": "andere dataset", "affects_conclusion": True, "reason": "r"}])
check("poort: één afwijking raakt de conclusie -> niet gehaald", not g["passed"], g)
g = gated(("geimplementeerd", "gedeeltelijk", "geimplementeerd"), und=("x",), impacts=minor[:1])
check("poort: impact niet voor elke afwijking -> niet gehaald", not g["passed"], g)
g = gated(("geimplementeerd", "gedeeltelijk", "geimplementeerd"), und=("x",))
check("poort: geen gap_impacts (ouder oordeel) -> strikt", not g["passed"], g)
g = gated(("geimplementeerd", "ontbreekt", "geimplementeerd"), impacts=[{"gap": "stap 2", "affects_conclusion": False}])
check("poort: ontbrekende stap -> nooit gehaald", not g["passed"], g)
g = gated(("geimplementeerd", "gedeeltelijk", "geimplementeerd"), impacts=minor[:1], valid=False)
check("poort: ongeldige meting -> niet gehaald", not g["passed"], g)
g = gated(("geimplementeerd", "gedeeltelijk", "geimplementeerd"), impacts=minor[:1], verdict="niet_conclusief")
check("poort: niet conclusief -> niet gehaald", not g["passed"], g)
g = gated(("geimplementeerd", "gedeeltelijk", "geimplementeerd"), impacts=[{"gap": "s", "reason": "geen oordeel"}])
check("poort: affects_conclusion ontbreekt -> telt als groot", not g["passed"], g)
g = ir.quality_gate({"fidelity_to_specification": {"assessment": "gedeeltelijk"},
                     "hypothesis_verdict": {"verdict": "verworpen"}})
check("poort: 'gedeeltelijk' zonder checklist -> niet gehaald", not g["passed"], g)
g = ir.enforce_consistency(base(), ok)["quality_gate"]
check("poort: volledig + conclusief -> gehaald", g["passed"], g)
g = ir.enforce_consistency(base(fid="sterk_vereenvoudigd", steps=("ontbreekt", "ontbreekt", "geimplementeerd")), ok)["quality_gate"]
check("poort: sterk vereenvoudigd -> niet gehaald", not g["passed"], g)
# het echte oordeel van de validatierun (28 okt): zonder gap_impacts blijft het strikt afgewezen
real = json.load(open("outputs/interpretation/Data_augmentation_strategies_for_improving_neural_network_generalization_"
                      "on_image_classification_with_limited_training_data_20261028_191440.json", encoding="utf-8"))["interpretation"]
check("poort: oordeel van 28 okt (zonder gap_impacts) blijft afgewezen", not ir.quality_gate(real)["passed"])

print("\n" + ("ALLES OK" if not fails else f"{len(fails)} MISLUKT: {fails}"))
