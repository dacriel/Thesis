"""
Maakt 'v2'-testcases: dezelfde hypothese als een bestaande testcase, maar opnieuw ontworpen
door het HUIDIGE ontwerp + validatieproces van de pipeline (met de sandbox-grenzen in de prompt).
Zo kan de testbank zowel meten (a) of de uitvoering betrouwbaarder is op een OUDE spec, als
(b) of het hele geheel (haalbare spec + uitvoering) de kwaliteitspoort vaker haalt.

Gebruik: python execution/testbench/make_v2_specs.py kws_h1_int8_quantization data_aug_h1_traditional
"""
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(ROOT)
sys.path.insert(0, ROOT)
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import run_pipeline as rp  # noqa: E402

SPEC_DIR = os.path.join(ROOT, "execution", "testbench", "specs")
for name in sys.argv[1:]:
    old = json.load(open(os.path.join(SPEC_DIR, name + ".json"), encoding="utf-8"))
    hypothesis = old.get("hypothesis")
    if not hypothesis:
        print(f"{name}: spec bevat geen 'hypothesis' -- overgeslagen")
        continue
    print(f"\n=== {name}: opnieuw ontwerpen en valideren ===")
    res = rp._design_and_validate_from_hypothesis(old["topic"], hypothesis, max_revision_rounds=2)
    spec = res["final_spec"]
    out = os.path.join(SPEC_DIR, name + "_v2.json")
    json.dump(spec, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"goedgekeurd: {res['fully_approved']} na {res['rounds_needed']} revisieronde(s) -> {out}")
    print("  OUD tools:", old["required_tools_or_libraries"])
    print("  NIEUW tools:", spec["required_tools_or_libraries"])
    for i, s in enumerate(spec["steps"], 1):
        print(f"    {i}. {s[:140]}")
