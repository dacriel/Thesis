"""Offline tests van de onderzoeksdirecteur + de adaptieve lus in run_pipeline.py (geen LLM, geen Docker)."""
import os, sys, json, tempfile, types
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(ROOT); sys.path.insert(0, ROOT)
os.environ.setdefault("OPENAI_API_KEY", "sk-dummy-offline-test")
import run_pipeline as rp
import research_director as rd

fails = []
def check(name, cond, extra=""):
    print(("OK   " if cond else "FAIL ") + name + ("" if cond else f"  -> {extra}"))
    if not cond: fails.append(name)

H = [{"hypothesis": f"Hypothesis {c}: technique {c} improves accuracy on CIFAR-10 subsets", "rationale_for_hypothesis": "r",
      "based_on_literature": False, "literature_papers_cited": [], "relation_to_other_hypotheses": "x"} for c in "ABC"]

def interp(fid="volledig", verdict="verworpen", valid=True):
    return {"fidelity_to_specification": {"assessment": fid, "explanation": "fe"},
            "hypothesis_verdict": {"verdict": verdict, "explanation": "ve"},
            "measurement_validity": {"valid": valid, "explanation": "mv"},
            "answer_to_research_question": "a", "key_findings": ["k"], "limitations": ["l"], "suggested_next_steps": ["s"]}

# ---- 1. harde regels (deterministisch) ----
valid_rejected = rd.summarize_attempt(1, dict(H[0], origin="planned"), {"success": True}, interp(), True)
invalid = rd.summarize_attempt(1, dict(H[0], origin="planned"), {"success": True},
                               interp(fid="gedeeltelijk", verdict="niet_conclusief", valid=False), False)
check("verworpen maar geldig -> GEEN redesign toegelaten",
      "redesign" not in rd.allowed_decisions([valid_rejected], H[1:]), rd.allowed_decisions([valid_rejected], H[1:]))
check("ongeldige meting -> redesign wel toegelaten", "redesign" in rd.allowed_decisions([invalid], H[1:]))
check("tweede redesign op rij niet toegelaten",
      "redesign" not in rd.allowed_decisions([dict(invalid, origin="redesign")], H[1:]))
check("geen geplande hypotheses meer -> enkel stop", rd.allowed_decisions([valid_rejected], []) == ["stop"])
same = {"decision": "adapted", "new_hypothesis": H[0]["hypothesis"], "relation_to_previous": "r"}
check("adapted die (nagenoeg) gelijk is aan een eerdere -> afgekeurd",
      rd._validate(same, ["stop", "next_planned", "adapted"], [valid_rejected], H[1:]))
new = {"decision": "adapted", "new_hypothesis": "Reducing the training subset to 100 images per class makes "
                                                "augmentation significantly beneficial for a small CNN", "relation_to_previous": "r"}
check("echte vervolghypothese -> geldig", not rd._validate(new, ["stop", "next_planned", "adapted"], [valid_rejected], H[1:]))
remaining = [dict(h) for h in H[1:]]
nxt = rd.apply_decision(new, H[0], 1, remaining)
check("adapted VERVANGT een geplande hypothese (totaal blijft <= plan)",
      len(remaining) == 1 and nxt["origin"] == "adapted" and nxt["replaces_planned_hypothesis"] == H[1]["hypothesis"], remaining)

# directeur-model dat ALTIJD redesign kiest bij een geldig, verworpen resultaat -> afgekeurd, terugval op plan
class FakeClient:
    def __init__(self, answers): self.answers, self.calls = list(answers), 0
    @property
    def chat(self): return self
    @property
    def completions(self): return self
    def create(self, **kw):
        self.calls += 1
        content = json.dumps(self.answers[min(self.calls - 1, len(self.answers) - 1)])
        return types.SimpleNamespace(choices=[types.SimpleNamespace(message=types.SimpleNamespace(content=content))])
rd.client = FakeClient([{"decision": "redesign", "rationale": "uitkomst tegenvallend", "redesign_guidance": "meer epochs"}])
rd.time.sleep = lambda s: None
d = rd.decide_next_step({"overarching_question": "q"}, [valid_rejected], [dict(h) for h in H[1:]])
check("model probeert p-hacking (redesign na verworpen) -> 3x afgekeurd, terugval next_planned",
      d["decision"] == "next_planned" and d.get("fallback") and rd.client.calls == 3, (d, rd.client.calls))

# ---- 2. de adaptieve lus in run_pipeline (alles gestubd) ----
def run_scenario(n_planned, director_answers, interps, run_id=None):
    calls = {"design": [], "director": 0}
    programme = {"topic": "T", "overarching_question": "q", "programme_rationale": "r", "hypotheses": H[:n_planned]}
    rp.formulate_research_programme = lambda topic, max_hypotheses: json.loads(json.dumps(programme))
    rp.save_research_programme = lambda p: "prog.json"
    def fake_design(topic, hyp, rounds, ctx=None):
        calls["design"].append((hyp, ctx))
        return {"final_spec": {"topic": topic, "hypothesis": hyp}, "rounds_needed": 0, "fully_approved": True}
    rp._design_and_validate_from_hypothesis = fake_design
    seq = iter(interps)
    def fake_quality_loop(report, topic, spec, allow_network, max_quality_rounds, stage_prefix, reference_code=None):
        return {"success": True, "attempts_log": [{"success": True, "code": "c"}]}, next(seq), [{"round": 0}]
    rp._run_execution_and_interpretation_with_quality_loop = fake_quality_loop
    answers = iter(director_answers)
    def fake_director(programme, attempts, remaining):
        calls["director"] += 1
        a = next(answers)
        problems = rd._validate(a, rd.allowed_decisions(attempts, remaining), attempts, remaining)
        assert not problems, problems
        return dict(a, allowed=rd.allowed_decisions(attempts, remaining))
    rp.decide_next_step = fake_director
    rp.write_thesis_chapters = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("niet nodig in deze test"))
    rp.save_pipeline_report = lambda report, folder="pipeline_runs": "report.json"
    rp.print_pipeline_summary = lambda report: None
    rep = rp.run_full_pipeline("T", skip_literature=True, max_experiments=n_planned,
                               resume_run_id=run_id) if run_id else rp.run_full_pipeline("T", skip_literature=True, max_experiments=n_planned)
    return rep, calls

rp.CHECKPOINT_ROOT = tempfile.mkdtemp()
rep, calls = run_scenario(3, [{"decision": "stop", "rationale": "vraag beantwoord"}], [interp()])
check("stop na experiment 1: 1 experiment, max 3, status niet 'gedeeltelijk'",
      rep["experiments_planned"] == 1 and rep["experiments_max"] == 3 and len(calls["design"]) == 1
      and "gedeeltelijke" not in rep["final_status"], (rep["experiments_planned"], rep["final_status"]))

rep, calls = run_scenario(2, [{"decision": "redesign", "rationale": "meting ongeldig", "redesign_guidance": "train langer"}],
                          [interp(fid="gedeeltelijk", verdict="niet_conclusief", valid=False), interp()])
check("redesign: zelfde hypothese, met context over de vorige problemen + richtlijn",
      len(calls["design"]) == 2 and calls["design"][1][0] == H[0]["hypothesis"]
      and "HERONTWERP" in (calls["design"][1][1] or "") and "train langer" in calls["design"][1][1], calls["design"])
check("redesign verbruikt een plek: totaal 2 = aantal geplande", rep["experiments_planned"] == 2)

rep, calls = run_scenario(3, [new, {"decision": "next_planned", "rationale": "past nog"}], [interp(), interp(), interp()])
hyps = [h for h, _ in calls["design"]]
check("adapted + next_planned: exp2 = vervolghypothese, exp3 = de LAATSTE geplande, max 3",
      hyps == [H[0]["hypothesis"], new["new_hypothesis"], H[2]["hypothesis"]] and rep["experiments_planned"] == 3, hyps)

rep, calls = run_scenario(1, [], [interp()])
check("1 geplande hypothese: geen directeur, exact 1 experiment", calls["director"] == 0 and rep["experiments_planned"] == 1)

# hervatten: de beslissing komt uit het checkpoint, de directeur wordt niet opnieuw aangeroepen
rep1, c1 = run_scenario(2, [{"decision": "stop", "rationale": "klaar"}], [interp()])
rid = rep1["run_id"]
rep2, c2 = run_scenario(2, [{"decision": "next_planned", "rationale": "ZOU NIET MOGEN"}], [interp(), interp()], run_id=rid)
check("hervatten: directeur-beslissing uit checkpoint, zelfde verloop",
      c2["director"] == 0 and rep2["experiments_planned"] == 1 and rep2["director_decisions"][0]["decision"] == "stop",
      (c2, rep2.get("director_decisions")))

# ---- 3. OpenAlex: 429 -> wachten en opnieuw, geen fout ----
sys.path.insert(0, os.path.join(ROOT, "pipeline"))
import openalex, urllib.error, io
seq429 = iter([urllib.error.HTTPError("u", 429, "Too Many", {"Retry-After": "1"}, None),
               urllib.error.HTTPError("u", 429, "Too Many", {}, None), None])
class Resp(io.BytesIO):
    def __enter__(self): return self
    def __exit__(self, *a): return False
def fake_urlopen(req, timeout=30):
    e = next(seq429)
    if e: raise e
    return Resp(json.dumps({"results": [{"id": "W1"}]}).encode())
waits = []
openalex.urllib.request.urlopen = fake_urlopen
openalex.time.sleep = lambda s: waits.append(s)
res = openalex.fetch_works({"search": "x"})
check("OpenAlex 429 per seconde twee keer -> kort wachten (Retry-After, dan backoff) en lukt",
      res == [{"id": "W1"}] and 1 in waits and 5 in waits and max(waits) < 60, waits)

# Het scenario van 26 okt: dagbudget op, OpenAlex zegt "wacht 29218 s" -> NIET wachten, meteen een fout,
# en volgende aanroepen falen meteen zonder aanvraag (tot de reset).
requests_made = {"n": 0}
def budget_gone(req, timeout=30):
    requests_made["n"] += 1
    raise urllib.error.HTTPError("u", 429, "Too Many", {"X-RateLimit-Reset": "29218", "X-RateLimit-Remaining": "0"}, None)
openalex.urllib.request.urlopen = budget_gone
waits.clear()
try:
    openalex.fetch_works({"search": "y"}); got = None
except openalex.OpenAlexUnavailable as e:
    got = e
try:
    openalex.fetch_works({"search": "z"}); got2 = None
except openalex.OpenAlexUnavailable as e:
    got2 = e
check("dagbudget op -> meteen OpenAlexUnavailable, geen urenlange wachttijd",
      got is not None and max(waits or [0]) < 60, (got, waits))
check("daarna geen nieuwe aanvragen meer tot de reset", got2 is not None and requests_made["n"] == 1, requests_made)
openalex._unavailable_until = 0.0

print("\nALLES OK" if not fails else f"\n{len(fails)} MISLUKT: {fails}")
sys.exit(1 if fails else 0)
