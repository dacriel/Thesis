"""
Eenmalige analyse: waarom wordt de kwaliteitspoort niet gehaald? Leest ALLE
bewaarde interpretaties (elke kwaliteitsronde apart) en telt (1) uitvoering
gelukt of niet, (2) fidelity-niveau, (3) bij gelukte uitvoeringen die niet
'volledig' scoren: welke reden de interpretatie-agent zelf geeft.
"""
import glob
import json
import os
import re
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

files = glob.glob(os.path.join(ROOT, "outputs", "interpretation", "*.json"))
rows = []
for f in files:
    try:
        d = json.load(open(f, encoding="utf-8"))
        fid = d["interpretation"]["fidelity_to_specification"]
        rows.append({
            "file": os.path.basename(f),
            "exec_ok": bool(d.get("execution_success")),
            "fidelity": fid.get("assessment"),
            "why": (fid.get("explanation") or "") + " " + " ".join(d["interpretation"].get("limitations") or []),
            "verdict": d["interpretation"].get("hypothesis_verdict", {}).get("verdict"),
        })
    except Exception:
        continue

MIN_DATE = sys.argv[1] if len(sys.argv) > 1 else "00000000"   # bv. 20260925: enkel rondes vanaf die datum
rows = [r for r in rows if (re.search(r"_(\d{8})_\d{6}\.json$", r["file"]) or [None, "0"])[1] >= MIN_DATE]
print(f"{len(rows)} interpretaties vanaf {MIN_DATE} (elke kwaliteitsronde apart geteld)\n")
print("Uitvoering:", dict(Counter("gelukt" if r["exec_ok"] else "mislukt" for r in rows)))
print("Fidelity  :", dict(Counter(r["fidelity"] for r in rows)))
print("Fidelity bij GELUKTE uitvoering:", dict(Counter(r["fidelity"] for r in rows if r["exec_ok"])))

ok_not_full = [r for r in rows if r["exec_ok"] and r["fidelity"] != "volledig"]
print(f"\nGelukte uitvoering maar niet 'volledig': {len(ok_not_full)} rondes. Redenen (trefwoorden, een ronde kan er meerdere hebben):")

CATS = {
    "synthetische/gesimuleerde data i.p.v. echte dataset": r"synthe|simulat|gesimuleerd|synthetisch|nep|fake|dummy data",
    "mock/placeholder/dummy-model i.p.v. echt model": r"mock|placeholder|dummy|vereenvoudigd model|logistic regression|logistische regressie|lineair model|linear model|simplistic|simplistisch",
    "geen echte hardware/apparaat/deployment": r"microcontroller|physical|fysiek|hardware|device|apparaat|deploy|edge|gpu|cuda",
    "ontbrekende framework/library": r"framework|pytorch|tensorflow|library|bibliotheek|niet beschikbaar|not available|unavailable|onbeschikbaar",
    "stap uit de spec overgeslagen/niet geimplementeerd": r"skipp|overgeslagen|niet uitgevoerd|niet geïmplementeerd|not implemented|niet geimplementeerd|ontbreekt|niet gebruikt|did not|niet toegepast",
    "statistiek ontbreekt/faalt (t-test, NaN)": r"t-test|ttest|statist|\bnan\b|significan",
}
cnt = Counter()
for r in ok_not_full:
    for name, rx in CATS.items():
        if re.search(rx, r["why"], re.I):
            cnt[name] += 1
for name, n in cnt.most_common():
    print(f"  {n:3d}/{len(ok_not_full)}  {name}")

print("\nVoorbeeldredenen (willekeurige 6, ingekort):")
import random
random.seed(1)
for r in random.sample(ok_not_full, min(6, len(ok_not_full))):
    print(f"- [{r['fidelity']}] {r['why'][:260].strip()}")
