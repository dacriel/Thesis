"""Offline test van de evaluatietools E1 (grounding audit), E3 (poort-overeenstemming) en E5 (proces, kost,
tijd). Geen LLM, geen netwerk. Draaien: python tests/test_evaluation.py"""
import csv, json, os, random, sys, tempfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)
for sub in ("evaluation", "evaluation/grounding_audit", "evaluation/gate_agreement", "evaluation/pipeline_metrics"):
    sys.path.insert(0, os.path.join(ROOT, sub))
import audit_thesis as at
import score_agreement as sa
import make_sheets as ms
import evaluate_pipeline_runs as epr

fails = []
def check(name, cond, extra=""):
    print(("OK   " if cond else "FAIL ") + name + ("" if cond else f"  -> {extra}"))
    if not cond: fails.append(name)

# --- E1: getallen herleiden, met kansniveau ---
idx = at.TraceIndex('{"acc": 0.42271, "p": 0.019, "n": 3000}')
check("afronden naar 4 decimalen herleidbaar", idx.contains("0.4227"))
check("percentage (x100) herleidbaar", idx.contains("42.27"))
check("afkappen telt niet (strenger dan NumberIndex)", not idx.contains("0.4228"))
check("ander getal niet herleidbaar", not idx.contains("0.5131"))
rng = random.Random(0)
big = at.TraceIndex(json.dumps([rng.random() for _ in range(20000)]))
est = at.ChanceEstimator(big)
check("kansniveau hoog voor 0.xx in een grote output", est("0.42") > 0.9, est("0.42"))
check("ook 0.xxxx is niet onderscheidend bij 20.000 getallen", est("0.4227") > 0.5, est("0.4227"))
small = at.ChanceEstimator(at.TraceIndex(json.dumps([rng.random() for _ in range(300)])))
check("0.xxxx wel onderscheidend bij 300 getallen", small("0.4227") <= at.DISCRIMINATIVE_MAX_CHANCE, small("0.4227"))
sources = {"output": '{"mean_acc": 0.4227, "sd": 0.0190}', "code": "epochs = 50", "design": "", "environment": "",
           "literature": ""}
res = at.trace_numbers({"results": "Accuracy was 0.4227 (SD 0.0190). A made-up value is 0.7313.",
                        "method": "We trained for 50 epochs."}, sources)
check("verzonnen getal gevonden", [u["number"] for u in res["untraced"]] == ["0.7313"], res["untraced"])
check("bron per getal", res["per_chapter"]["method"]["by_source"]["code"] == 1, res["per_chapter"]["method"])
check("onderscheidende resultaatgetallen geteld", res["discriminative_result_numbers"] == 3, res)
check("is_result_number: 10 seeds is geen resultaat", not at.is_result_number("10", "with 10 seeds"))
check("is_result_number: 12 % wel", at.is_result_number("12", "an increase of 12 %"))

rows = at.claim_sample({"discussion": "Mixup helps (Zhang et al., 2018). Accuracy 0.42 (SD 0.0190). See (Gao, 2025)."},
                       [{"cite_as": "(Zhang et al., 2018)", "title": "mixup", "paper_id": "x", "results": "r"}], 10, 0)
check("claimsteekproef: enkel auteur-jaar-citaten", sorted(r["citation"] for r in rows) == ["Gao, 2025", "Zhang et al., 2018"], rows)
check("claimsteekproef: bewijs gekoppeld", any(r["paper_title"] == "mixup" for r in rows), rows)
cites = at.intext_citations("Flajolet et al. (2007) introduced HLL; Karppa and Pagh (2022) and Ertl's (2017) work. "
                            "Mixup (Zhang et al., 2018; Gao, 2025). SD (0.0138).")
check("citaten: verhalend en tussen haakjes", sorted(cites) == sorted(
    ["Flajolet et al., 2007", "Karppa and Pagh, 2022", "Ertl, 2017", "Zhang et al., 2018", "Gao, 2025"]), cites)
nrows = at.claim_sample({"literature_review": "Flajolet et al. (2007) introduced HyperLogLog."},
                        [{"cite_as": "(Flajolet et al., 2007)", "title": "HyperLogLog", "paper_id": "y"}], 5, 0)
check("claimsteekproef: verhalend citaat gekoppeld aan bewijs", nrows and nrows[0]["paper_title"] == "HyperLogLog", nrows)
with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, "c.csv")
    for i, r in enumerate(rows): r["label"] = "supported" if i == 0 else "not_supported"
    at.write_claims_csv(rows, p)
    s = at.score_claims(p)
    check("claims scoren", s["labelled"] == 2 and s["not_supported"] == 0.5 and s["pass"] is False, s)

# --- E3: kappa en scoren ---
check("kappa perfecte overeenstemming", sa.cohen_kappa([True, False, True], [True, False, True]) == 1.0)
check("kappa toeval = 0", sa.cohen_kappa([True, True, False, False], [True, False, True, False]) == 0.0)
with tempfile.TemporaryDirectory() as d:
    key = [{"unit": i, "gate_accepts": g, "exec_path": f"e{i}"} for i, g in enumerate([True, True, False, False, True], 1)]
    json.dump({"units": key}, open(os.path.join(d, "_key.json"), "w"))
    with open(os.path.join(d, "labels.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["unit", "sheet", "valid", "flaw", "severity", "note"])
        w.writerows([[1, "", "yes", "none", "", ""], [2, "", "no", "leakage", "", ""], [3, "", "no", "undertrained", "", ""],
                     [4, "", "no", "did_not_run", "", ""], [5, "", "no", "too_few_seeds", "minor", ""]])
    r = sa.score(d)
    check("E3: ten onrechte aanvaard, ernstig vs. klein", r["severe_accepted"] == 1 and r["minor_accepted"] == 1, r)
    check("E3: drempel ernstig niet gehaald", r["pass"]["severe_accepted"] is False, r["pass"])
check("E3: poortregel", ms.gate_passed({"fidelity_to_specification": {"assessment": "volledig"},
                                        "hypothesis_verdict": {"verdict": "verworpen"}})
      and not ms.gate_passed({"fidelity_to_specification": {"assessment": "volledig"},
                              "hypothesis_verdict": {"verdict": "niet_conclusief"}}))

# --- E5: voltooiing, kost, tijd, ontdubbelen ---
def report(grading="ok", cost=6.0, hours=3.0, run_id="r1"):
    return {"topic": "t", "run_id": run_id, "started_at": "2026-11-05T01:00:00",
            "stages": {"thesis_chapters": {"status": "ok", "duration_seconds": hours * 3600 - 10},
                       "thesis_grading": {"status": grading, "duration_seconds": 10, "error": "boom"}},
            "cost_estimate": {"total_eur": cost, "per_stage_usd": {"experiment_1_execution": 1.0, "thesis_grading": 0.5}}}
runs = [epr.evaluate_run(report(run_id=f"r{i}", cost=c, hours=h)) | {"_source": f"r{i}.json"}
        for i, (c, h) in enumerate([(5, 2), (7, 3), (9, 4), (12, 20), (6, 5), (8, 3), (6, 4)])]
runs.append(epr.evaluate_run(report(grading="mislukt", run_id="r9")) | {"_source": "r9.json"})
e5 = epr.e5_summary(runs)
check("E5: voltooiing", e5["completion_counts"] == {"complete": 7, "partial": 1, "failed": 0}, e5["completion_counts"])
check("E5: 7 van 8 compleet haalt de drempel", e5["pass"]["complete_share"] is True, e5["pass"])
check("E5: mediane kost", e5["cost_eur"]["median"] == 6.5 and e5["pass"]["median_cost"], e5["cost_eur"])
check("E5: mediane wandkloktijd", e5["wall_clock_hours"]["median"] == 3.5, e5["wall_clock_hours"])
check("E5: oorzaak bij niet-compleet", "thesis_grading" in (e5["failure_causes"][0]["cause"] or ""), e5["failure_causes"])
check("E5: kost per stagetype", "experiment_*_execution" in e5["mean_cost_usd_per_stage_type"], e5["mean_cost_usd_per_stage_type"])
dup = epr.dedupe_resumed([{"run_id": "a", "_source": "x_20261026.json"}, {"run_id": "a", "_source": "x_20261027.json"},
                          {"run_id": None, "_source": "old.json"}])
runs6 = runs[:5] + runs[-1:]
check("E5: 5 van 6 haalt 7/8-drempel niet", epr.e5_summary(runs6)["pass"]["complete_share"] is False)
check("E5: hervatte run één keer, laatste verslag", len(dup) == 2 and any(r["_source"] == "x_20261027.json" for r in dup), dup)

print("\nALLES OK" if not fails else f"\n{len(fails)} MISLUKT: {fails}")
sys.exit(1 if fails else 0)
