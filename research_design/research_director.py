"""
Onderzoeksdirecteur (26 okt 2026): beslist NA elk deelexperiment wat er daarna gebeurt.

Waarom: het onderzoeksprogramma legde vroeger 1-3 deelhypotheses vast die ALLEMAAL uitgevoerd werden,
los van elkaar. Experiment 2 en 3 konden zo niets leren van experiment 1, en een vooraf vastgelegde
hypothese paste soms slecht (in de run van 26 okt ging een deelhypothese over segmentatie-
nauwkeurigheid voor een onderwerp over beeldclassificatie). Nu is het programma een PLAN: de
deelexperimenten draaien na elkaar, en na elk experiment kiest deze stap één van vier opties:

  stop          de overkoepelende vraag is voldoende beantwoord met geldige, conclusieve resultaten
  next_planned  de volgende geplande deelhypothese, ongewijzigd
  adapted       de volgende geplande deelhypothese wordt VERVANGEN door een vervolghypothese die
                expliciet voortbouwt op wat gevonden werd (een andere, verwante vraag)
  redesign      dezelfde hypothese opnieuw, met een nieuwe methodologie -- ENKEL als het vorige
                experiment geen geldige meting opleverde (dan is er nog geen resultaat)

HARDE REGELS (deterministisch, niet aan het model overgelaten):
  - het aantal experimenten overschrijdt NOOIT het aantal geplande deelhypotheses (een vervolg-
    experiment vervangt een gepland experiment, het komt er niet bij);
  - "redesign" enkel als het vorige experiment de kwaliteitspoort NIET haalde wegens een ongeldige
    of ontrouwe meting, en hoogstens één keer per hypothese. NOOIT omdat een hypothese verworpen
    werd: een experiment herhalen tot de uitkomst bevalt is p-hacking;
  - een "adapted"-hypothese moet echt verschillen van elke eerdere en geplande hypothese;
  - elke beslissing + motivering wordt gelogd (run-verslag en thesis).
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "literature"))
from llm_providers import get_client_and_model  # noqa: E402
from openalex import title_similarity  # noqa: E402  (genormaliseerde tekstgelijkenis, 0-1)

client, MODEL = get_client_and_model("research_director")

DECISIONS = ("stop", "next_planned", "adapted", "redesign")
MAX_HYPOTHESIS_SIMILARITY = 0.85   # daarboven telt een "nieuwe" hypothese als dezelfde


def summarize_attempt(index: int, h_entry: dict, exec_report: dict | None, interpretation: dict | None,
                      gate_passed: bool) -> dict:
    """Compacte samenvatting van één uitgevoerd (of mislukt) deelexperiment voor de directeur."""
    if interpretation is None:
        return {"index": index, "hypothesis": h_entry["hypothesis"], "origin": h_entry.get("origin", "planned"),
                "outcome": "geen bruikbaar resultaat (ontwerp, uitvoering of interpretatie mislukte)",
                "gate_passed": False, "valid_measurement": False}
    mv = interpretation.get("measurement_validity") or {}
    fid = interpretation["fidelity_to_specification"]
    verdict = interpretation["hypothesis_verdict"]
    return {
        "index": index, "hypothesis": h_entry["hypothesis"], "origin": h_entry.get("origin", "planned"),
        "execution_succeeded": bool(exec_report and exec_report.get("success")),
        "gate_passed": gate_passed,
        "valid_measurement": bool(exec_report and exec_report.get("success")) and mv.get("valid", True)
                             and fid["assessment"] == "volledig",
        "verdict": verdict["verdict"], "verdict_explanation": verdict.get("explanation", ""),
        "fidelity": fid["assessment"], "fidelity_explanation": fid.get("explanation", ""),
        "measurement_validity": mv.get("explanation", ""),
        "answer_to_research_question": interpretation.get("answer_to_research_question", ""),
        "key_findings": interpretation.get("key_findings", [])[:6],
        "limitations": interpretation.get("limitations", [])[:6],
        "suggested_next_steps": interpretation.get("suggested_next_steps", [])[:5],
    }


def allowed_decisions(attempts: list[dict], remaining_planned: list[dict]) -> list[str]:
    """Welke beslissingen toegelaten zijn, puur uit de feiten (geen LLM)."""
    allowed = ["stop"]
    if remaining_planned:
        allowed += ["next_planned", "adapted"]
    last = attempts[-1]
    already_redesigned = last.get("origin") == "redesign"
    if remaining_planned and not last["gate_passed"] and not last["valid_measurement"] and not already_redesigned:
        allowed.append("redesign")
    return allowed


DIRECTOR_PROMPT = """Je bent de onderzoeksdirecteur van een volledig autonoom onderzoeksproject. Je krijgt de
overkoepelende onderzoeksvraag, de deelexperimenten die al uitgevoerd zijn (met hun uitkomst), de nog
geplande deelhypotheses, en de beslissingen die je mag nemen. Beslis wat er NU gebeurt:

- "stop": de overkoepelende vraag is VOLDOENDE beantwoord met geldige, conclusieve resultaten, en een
  extra experiment zou weinig toevoegen. Een verworpen hypothese kan een volwaardig antwoord zijn.
- "next_planned": voer de volgende geplande deelhypothese ongewijzigd uit (ze past nog steeds).
- "adapted": vervang de volgende geplande deelhypothese door een VERVOLGHYPOTHESE die expliciet
  voortbouwt op de resultaten: bv. een verworpen hypothese met een plausibele verklaring (schaal,
  datagrootte, modelcapaciteit) toetsen, of nagaan of een bevestigd effect generaliseert. Het moet een
  ANDERE, nieuwe vraag zijn -- nooit hetzelfde experiment nog eens. Ze moet even toetsbaar zijn als de
  rest: falsifieerbaar, met metriek en vergelijking, haalbaar op CPU (2 kernen, geen GPU).
- "redesign": dezelfde hypothese opnieuw met een NIEUWE methodologie, omdat het vorige experiment GEEN
  geldige meting opleverde. Beschrijf in "redesign_guidance" concreet wat er aan de opzet moet
  veranderen om de gemelde problemen op te lossen.

STRIKT VERBODEN: een experiment opnieuw (laten) doen omdat de hypothese verworpen werd of de uitkomst
tegenvalt. Een verworpen hypothese is een geldig resultaat; enkel een ONGELDIGE meting rechtvaardigt
"redesign". Kies enkel uit de toegelaten beslissingen.

NA EEN VERWORPEN HYPOTHESE (27 okt 2026): zoek NIET verder naar een opzet waarin het verwachte effect
toch opduikt -- dat is een vorm van p-hacking over experimenten heen (in een eerdere run koos de directeur
twee keer na elkaar een "misschien werkt het wel onder deze voorwaarde"-hypothese). Een goede vervolgstap
TOETST DE VERKLARING van het nulresultaat: welke eigenschap van de opzet (trainingsbudget, datagrootte,
modelcapaciteit, sterkte van de ingreep, statistische power) zou het resultaat kunnen verklaren, en hoe
toets je dat met ÉÉN gecontroleerde wijziging t.o.v. het vorige experiment? Formuleer de vervolghypothese
zo dat zowel bevestiging als verwerping iets leert over WAAROM. Is de overkoepelende vraag met de geldige
resultaten al beantwoord, dan is "stop" de juiste keuze. Leg in "rationale" uit welke verklaring je toetst.

Antwoord UITSLUITEND met JSON:
{"decision": "...", "rationale": "... (2-4 zinnen, verwijs naar concrete resultaten)",
 "new_hypothesis": "... (enkel bij adapted, anders leeg)",
 "relation_to_previous": "... (enkel bij adapted: hoe dit voortbouwt op welk experiment)",
 "redesign_guidance": "... (enkel bij redesign)"}"""


def _validate(decision: dict, allowed: list[str], attempts: list[dict], remaining_planned: list[dict]) -> list[str]:
    problems = []
    d = decision.get("decision")
    if d not in allowed:
        problems.append(f"beslissing {d!r} is niet toegelaten (toegelaten: {allowed})")
    if d == "adapted":
        new = str(decision.get("new_hypothesis") or "").strip()
        if not new:
            problems.append("bij 'adapted' ontbreekt new_hypothesis")
        else:
            for other in [a["hypothesis"] for a in attempts] + [h["hypothesis"] for h in remaining_planned]:
                if title_similarity(new, other) >= MAX_HYPOTHESIS_SIMILARITY:
                    problems.append(f"new_hypothesis is (nagenoeg) dezelfde als een eerdere/geplande: {other[:120]!r}")
                    break
        if not str(decision.get("relation_to_previous") or "").strip():
            problems.append("bij 'adapted' ontbreekt relation_to_previous")
    if d == "redesign" and not str(decision.get("redesign_guidance") or "").strip():
        problems.append("bij 'redesign' ontbreekt redesign_guidance")
    return problems


def decide_next_step(programme: dict, attempts: list[dict], remaining_planned: list[dict],
                     max_retries: int = 2) -> dict:
    """Geeft de (gevalideerde) beslissing terug, met "allowed" en eventueel "fallback" erbij."""
    allowed = allowed_decisions(attempts, remaining_planned)
    if allowed == ["stop"]:
        return {"decision": "stop", "rationale": "Geen geplande deelhypotheses meer over (maximum bereikt).",
                "allowed": allowed, "automatic": True}

    user = (f"OVERKOEPELENDE ONDERZOEKSVRAAG: {programme['overarching_question']}\n"
            f"PROGRAMMA-RATIONALE: {programme.get('programme_rationale', '')}\n\n"
            f"UITGEVOERDE DEELEXPERIMENTEN:\n{json.dumps(attempts, ensure_ascii=False, indent=1)}\n\n"
            f"NOG GEPLANDE DEELHYPOTHESES (nog {len(remaining_planned)} experiment(en) mogelijk):\n"
            + "\n".join(f"- {h['hypothesis']}" for h in remaining_planned)
            + f"\n\nTOEGELATEN BESLISSINGEN: {allowed}")
    feedback = ""
    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=MODEL, max_tokens=1200 + attempt * 600, response_format={"type": "json_object"},
                messages=[{"role": "system", "content": DIRECTOR_PROMPT}, {"role": "user", "content": user + feedback}],
            )
            decision = json.loads(response.choices[0].message.content)
            problems = _validate(decision, allowed, attempts, remaining_planned)
            if not problems:
                decision["allowed"] = allowed
                return decision
            feedback = ("\n\nJE VORIGE BESLISSING WERD AUTOMATISCH AFGEKEURD:\n- " + "\n- ".join(problems))
            print(f"  Beslissing afgekeurd ({'; '.join(problems)}), opnieuw...")
        except Exception as e:
            print(f"  Directeur-aanroep poging {attempt + 1} mislukt ({e}), opnieuw...")
            time.sleep(5 * (attempt + 1))
    # Veilige terugval: het plan volgen (of stoppen als er niets meer gepland is). Nooit "redesign"
    # of "adapted" zonder geldige, gevalideerde beslissing.
    fallback = "next_planned" if "next_planned" in allowed else "stop"
    return {"decision": fallback, "rationale": "Geen geldige beslissing van de directeur na meerdere pogingen; "
                                               "het oorspronkelijke plan wordt gevolgd.",
            "allowed": allowed, "fallback": True}


def apply_decision(decision: dict, current: dict, attempts_index: int, remaining_planned: list[dict]) -> dict | None:
    """Zet een beslissing om in de volgende hypothese-entry (of None bij stop). Haalt de vervangen/
    uitgevoerde geplande hypothese uit 'remaining_planned' (de lijst wordt ter plaatse aangepast), zodat
    het totaal nooit het aantal geplande deelhypotheses overschrijdt."""
    d = decision["decision"]
    if d == "stop" or not remaining_planned:
        return None
    replaced = remaining_planned.pop(0)
    if d == "next_planned":
        return dict(replaced, origin="planned")
    if d == "adapted":
        return {
            "hypothesis": decision["new_hypothesis"].strip(),
            "rationale_for_hypothesis": decision.get("rationale", ""),
            "based_on_literature": False,
            "literature_papers_cited": [],
            "relation_to_other_hypotheses": decision.get("relation_to_previous", ""),
            "origin": "adapted", "motivated_by_experiment": attempts_index,
            "replaces_planned_hypothesis": replaced["hypothesis"],
        }
    if d == "redesign":
        return dict(current, origin="redesign", redesign_of_experiment=attempts_index,
                    redesign_guidance=decision.get("redesign_guidance", ""),
                    replaces_planned_hypothesis=replaced["hypothesis"])
    return None
