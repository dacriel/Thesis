"""Offline test van de deterministische kant van het gestructureerd schrijven (fact_sheet.py,
writing_checks.py) en van de ingekorte appendices voor de beoordeling. Geen LLM.
Draaien: python execution/testbench/test_writing.py"""
import json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(ROOT)
for sub in ("", "thesis_writing", "grading"):
    sys.path.insert(0, os.path.join(ROOT, sub))
from fact_sheet import NumberIndex, numbers_in_text, unverified_numbers, verify_facts, pipeline_facts, format_facts
from writing_checks import (Context, Section, citation_key, citations_in_text, deterministic_problems,
                            verdict_problems)
from llm_text import word_count

fails = []
def check(name, cond, extra=""):
    print(("OK   " if cond else "FAIL ") + name + ("" if cond else f"  -> {extra}"))
    if not cond: fails.append(name)

src = json.dumps({"baseline": 0.57368, "rotation": 0.5569, "p_holm": 0.38716, "n_train": 5000, "lr": 0.001,
                  "diff": -0.01678, "epochs": 30})
idx = NumberIndex(src)

# 1. getallen terugvinden: afronden, procenten, duizendtallen, tekens
check("afgerond getal gevonden", idx.contains("0.5737") and idx.contains("0.574"))
check("proportie als procent gevonden", idx.contains("57.37") and idx.contains("57.4"))
check("duizendtal met komma", idx.contains("5,000"))
check("verschil zonder minteken", idx.contains("0.0168") and idx.contains("1.68"))
check("verzonnen getal niet gevonden", not idx.contains("0.6123") and not idx.contains("42.7"), [idx.contains("0.6123")])

# 2. welke getallen in tekst tellen
nums = numbers_in_text("On CIFAR-10 in 2025, Experiment 2 used 5,000 images and 30 epochs; Table 4 shows 0.574 "
                       "(see Figure 3). ResNet18 had 3 blocks.\n## 3.2 Data 99.9")
check("namen/jaren/kleine telwoorden/verwijzingen/koppen genegeerd", nums == ["5,000", "30", "0.574"], nums)
check("onverifieerbaar getal gevonden", unverified_numbers("accuracy rose to 0.6123 after 30 epochs", idx) == ["0.6123"])

# 3. feiten met onverifieerbare getallen vallen weg
kept, removed = verify_facts({"data": [{"fact": "The training subset has 5,000 images."},
                                       {"fact": "Images were resized to 64 pixels."}],
                              "unknown_section": [{"fact": "x"}]}, idx)
check("feit met verzonnen getal verwijderd", kept == {"data": ["The training subset has 5,000 images."]}
      and removed[0]["unverified_numbers"] == ["64"], (kept, removed))

# 4. citaties
check("citation_key", citation_key("(Kumar et al., 2025)") == ("kumar", "2025")
      and citation_key("(Gao, 2025)") == ("gao", "2025"))
cites = citations_in_text("As shown by Okafor et al. (2018) and in (Gao, 2025; Kumar et al., 2025), CIFAR-10 (2009).")
keys = sorted((c[0], c[1]) for c in cites)
check("citaties in tekst herkend", ("okafor", "2018") in keys and ("gao", "2025") in keys and ("kumar", "2025") in keys, keys)

# 5. deterministische sectiecontrole
ctx = Context(client=None, writer_model="x", check_client=None, check_model="x", number_index=idx,
              verdicts={1: "rejected", 2: "rejected"})
sec = Section("t", "### T", "", "", min_words=20, max_words=60, allowed_citations={("gao", "2025")}, require_table=True)
text = ("The baseline reached 0.5737 while rotation reached 0.6123 (Kumar et al., 2025). We delve into this. "
        "The hypothesis was therefore inconclusive.")
probs = " | ".join(deterministic_problems(text, sec, ctx))
check("te kort gemeld", "Too short" in probs, probs)
check("verzonnen getal gemeld", "0.6123" in probs, probs)
check("niet-toegelaten citatie gemeld", "Kumar" in probs, probs)
check("verboden zin gemeld", "delve into" in probs, probs)
check("ontbrekende tabel gemeld", "table" in probs, probs)
check("verkeerd oordeelwoord gemeld", "inconclusive" in probs, probs)
check("'not inconclusive' geen probleem", verdict_problems("The hypothesis was rejected, not inconclusive.", ctx.verdicts) == [])
check("opsomming van oordelen geen probleem", verdict_problems(
    "The judge gave a verdict on the hypothesis: confirmed, rejected or inconclusive.", ctx.verdicts) == [])
good = ("| Condition | Mean |\n|---|---|\n| baseline | 0.5737 |\n\nThe baseline reached 0.5737 and rotation "
        "0.5569, a difference of 0.0168 that was not significant after Holm correction (adjusted p = 0.387), "
        "as in comparable work (Gao, 2025).")
check("correcte sectie zonder problemen", deterministic_problems(good, sec, ctx) == [], deterministic_problems(good, sec, ctx))
check("woordtelling negeert koppen en tabelscheiding", word_count("# Title\n|---|---|\nOne two three.") == 3)

# 6. pipeline-feiten: dataset uit de output, ook zonder data_resource; oordeel in het Engels
exp = {"index": 2, "hypothesis_entry": {"origin": "adapted"},
       "spec": {"hypothesis": "H", "experiment_type": "t", "research_question": "q", "rationale": "r", "steps": []},
       "exec_report": {"data_resource": None, "attempts_made": 1, "max_attempts": 3,
                       "final_output": {"dataset_used": "echt: CIFAR-10 (voorgeïnstalleerd)"}},
       "interp": {"hypothesis_verdict": {"verdict": "verworpen", "explanation": "e"},
                  "fidelity_to_specification": {"assessment": "volledig", "explanation": "f"}},
       "quality_log": [{"round": 0, "fidelity": "gedeeltelijk", "hypothesis_verdict": "verworpen", "answer_excerpt": "worse"},
                       {"round": 1, "fidelity": "volledig", "hypothesis_verdict": "verworpen"}]}
prog = {"director_decisions": [{"after_experiment": 1, "decision": "adapted", "rationale": "because"}]}
pf = pipeline_facts(exp, prog)
check("dataset_used uit de output", "CIFAR-10" in pf["dataset_used"], pf["dataset_used"])
check("beslissing van de directeur gekoppeld", pf["director_decision_before"]["rationale"] == "because")
check("vroegere kwaliteitsronde met resultaat vermeld", "worse" in pf["quality_rounds"][0])
sheet = {"index": 2, "short_title": "T", "facts": {"data": ["a"]}, "pipeline": pf}
check("oordeel in het Engels in de fiche", "REJECTED" in format_facts(sheet) and "VERWORPEN" not in format_facts(sheet))

# 7. beoordeling: appendices ingekort, hoofdtekst ongemoeid
from grade_thesis import text_for_grading
doc = ("# Chapter 1\nBody text.\n\n# Appendices\n\n# Appendix A\n```python\n" + "x = 1\n" * 5000 + "```\n\n"
       "# Appendix B\n```json\n" + json.dumps({"runs": list(range(20000)), "mean": 0.5}) + "\n```")
short = text_for_grading(doc)
check("appendices ingekort", len(short) < 20000 and "Body text." in short and '"mean": 0.5' in short, len(short))
check("zonder appendices ongewijzigd", text_for_grading("# A\ntext") == "# A\ntext")

print("\n" + ("ALLES OK" if not fails else f"{len(fails)} MISLUKT: {fails}"))
