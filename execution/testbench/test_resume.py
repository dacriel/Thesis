"""Offline test van het hervatten (checkpoints) in run_pipeline.py met NEPPE stappen: geen LLM, geen Docker.
Draaien: python execution/testbench/test_resume.py"""
import os, sys, tempfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(ROOT); sys.path.insert(0, ROOT)
import run_pipeline as rp

rp.CHECKPOINT_ROOT = tempfile.mkdtemp()
fails = []
def check(name, cond, extra=""):
    print(("OK   " if cond else "FAIL ") + name + ("" if cond else f"  -> {extra}"))
    if not cond: fails.append(name)

# 1. basis: een geslaagde stage wordt bij hervatten niet opnieuw uitgevoerd
calls = {"n": 0}
def work():
    calls["n"] += 1
    return {"x": calls["n"]}
r1 = {"run_id": "t1", "stages": {}}
out1 = rp._stage(r1, "a", work)
r2 = {"run_id": "t1", "stages": {}}
out2 = rp._stage(r2, "a", work)
check("stage 1x uitgevoerd, 2e keer uit checkpoint", calls["n"] == 1 and out1 == out2 == {"x": 1}, (calls, out1, out2))
check("resumed-vlag gezet", r2["stages"]["a"].get("resumed") is True and r1["stages"]["a"].get("resumed") is None)

# 2. mislukte stage wordt NIET gecheckpoint
def boom():
    raise RuntimeError("stuk")
r3 = {"run_id": "t2", "stages": {}}
check("mislukte stage geeft None", rp._stage(r3, "b", boom) is None)
ok_calls = {"n": 0}
def fixed():
    ok_calls["n"] += 1; return 5
r4 = {"run_id": "t2", "stages": {}}
check("mislukte stage wordt bij hervatten opnieuw geprobeerd", rp._stage(r4, "b", fixed) == 5 and ok_calls["n"] == 1)

# 3. zonder run_id (testbank): geen checkpoints
r5 = {"stages": {}}
c = {"n": 0}
def w2():
    c["n"] += 1; return 1
rp._stage(r5, "z", w2); rp._stage({"stages": {}}, "z", w2)
check("zonder run_id geen checkpoint", c["n"] == 2)

# 4. kwaliteitslus: crash in ronde 1 -> hervatten slaat ronde 0 over en schrijft geen duplicaten
counts = {"exec": 0, "interp": 0, "save_exec": 0, "save_interp": 0}
state = {"crash_round1": True}

def fake_exec(spec, **kw):
    counts["exec"] += 1
    return {"success": True, "attempts_made": 1, "attempts_log": [{"success": True, "code": "print(1)"}], "topic": "t"}

def fake_interp(report):
    counts["interp"] += 1
    if counts["interp"] == 2 and state["crash_round1"]:
        raise RuntimeError("API weg")
    fid = "gedeeltelijk" if counts["interp"] == 1 else "volledig"
    return {"fidelity_to_specification": {"assessment": fid, "explanation": "x"},
            "hypothesis_verdict": {"verdict": "verworpen", "explanation": "y"}}

def fake_save_exec(r):
    counts["save_exec"] += 1; return f"exec_{counts['save_exec']}.json"
def fake_save_interp(topic, r, i):
    counts["save_interp"] += 1; return f"interp_{counts['save_interp']}.json"

rp.run_experiment_with_retries, rp.interpret_results = fake_exec, fake_interp
rp.save_execution_report, rp.save_interpretation = fake_save_exec, fake_save_interp
rp._build_fidelity_feedback = lambda i: "feedback"

rep = {"run_id": "t3", "stages": {}}
e, i, log = rp._run_execution_and_interpretation_with_quality_loop(rep, "topic", {"topic": "t"}, allow_network=False, max_quality_rounds=2, stage_prefix="experiment_1_")
# Sinds 26 okt 2026: een crash in een LATERE ronde laat het deelexperiment niet meer vallen, maar
# behoudt de beste eerdere ronde (hier ronde 0, 'gedeeltelijk'), met een notitie in de log.
check("eerste poging: crash in interpretatie ronde 1 behoudt ronde 0",
      i is not None and i["fidelity_to_specification"]["assessment"] == "gedeeltelijk"
      and "crashte" in log[-1].get("note", "")
      and counts == {"exec": 2, "interp": 2, "save_exec": 2, "save_interp": 1}, (counts, log))

state["crash_round1"] = False
rep2 = {"run_id": "t3", "stages": {}}
e, i, log = rp._run_execution_and_interpretation_with_quality_loop(rep2, "topic", {"topic": "t"}, allow_network=False, max_quality_rounds=2, stage_prefix="experiment_1_")
check("hervat: geen enkele geslaagde uitvoering opnieuw gedraaid (ronde 0 en ronde 1 uit checkpoint)", counts["exec"] == 2, counts)
check("hervat: gate gehaald in ronde 1", i is not None and i["fidelity_to_specification"]["assessment"] == "volledig" and log[-1]["round"] == 1, log)
check("hervat: ronde 0 schreef geen duplicaat-rapport", counts["save_exec"] == 2 and counts["save_interp"] == 2, counts)
check("hervat: pad van ronde 0 hergebruikt", rep2["stages"]["experiment_1_execution"]["path"] == "exec_1.json", rep2["stages"]["experiment_1_execution"])

print("\n" + ("ALLES OK" if not fails else f"{len(fails)} MISLUKT: {fails}"))
