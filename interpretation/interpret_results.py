import os
import sys
import json
import time
import glob
from datetime import datetime
from dotenv import load_dotenv

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "execution"))
from llm_providers import get_client_and_model  # noqa: E402
import paths  # noqa: E402
from convergence import convergence_problems  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "thesis_writing"))
from llm_text import compact_output  # noqa: E402

# Op Windows kan de console-encoding (cp1252) crashen op bepaalde Unicode-tekens
# in AI-gegenereerde tekst (bv. accenten buiten West-Europese talen). Dit zorgt
# dat print() zulke tekens vervangt i.p.v. de hele run te laten crashen NA een
# geslaagde, maar nog niet opgeslagen, interpretatie.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

load_dotenv()

# Zie llm_providers.py: welke provider/model de "interpretation"-stap gebruikt,
# staat daar centraal ingesteld.
client, MODEL = get_client_and_model("interpretation")


# ---------------------------------------------------------
# STAP 0: Laatste uitvoeringsverslag inladen
# ---------------------------------------------------------

def find_latest_execution_report(folder: str = paths.EXECUTION) -> str:
    files = glob.glob(os.path.join(folder, "*.json"))
    if not files:
        raise FileNotFoundError(
            f"Geen uitvoeringsverslagen gevonden in '{folder}'. Draai eerst "
            f"execution/execute_experiment.py."
        )
    return max(files, key=os.path.getmtime)


def load_execution_report(filepath: str) -> dict:
    with open(filepath, encoding="utf-8") as f:
        return json.load(f)


def get_last_attempt(report: dict) -> dict | None:
    """De laatste poging is ofwel de geslaagde poging, ofwel (bij een volledig
    mislukt experiment) de poging met de meest recente/relevante foutmelding."""
    attempts = report.get("attempts_log") or []
    return attempts[-1] if attempts else None


# ---------------------------------------------------------
# STAP 1: Interpretatie-agent — resultaten grounded bespreken/duiden
# ---------------------------------------------------------
# Zelfde grondingsfilosofie als extract_deep_summary()/check_hallucination() in
# literature_study.py: enkel claims maken op basis van wat er letterlijk in het
# uitvoeringsverslag staat, expliciet "niet te bepalen" zeggen waar dat past, en
# NIET overdreven zelfverzekerd zijn over de resultaten van wat vaak een sterk
# vereenvoudigd experiment is.

INTERPRETATION_SYSTEM_PROMPT = """Je bent een onderzoeksassistent die de resultaten
van een automatisch ontworpen EN automatisch uitgevoerd experiment bespreekt en
duidt, voor een masterproef over een AI-systeem dat zelfstandig CS-onderzoek doet.

Je krijgt: de oorspronkelijke experiment-specificatie (onderzoeksvraag, rationale,
geplande stappen, verwachte output, gekende risico's/beperkingen), de effectief
UITGEVOERDE Python-code (die van de sandbox-uitvoering, mogelijk na één of meerdere
automatische herstelpogingen), de stdout van die uitvoering, en het uiteindelijke
resultaat (output.json) — of, bij een mislukt experiment, de laatste foutmelding.

Je taak, in deze volgorde:

1. BEANTWOORD DE ONDERZOEKSVRAAG op basis van de CONCRETE cijfers/resultaten in de
   output — enkel als het experiment geslaagd is. Wees specifiek (gebruik de
   werkelijke getallen), niet vaag.
2. BEOORDEEL DE OORSPRONKELIJKE HYPOTHESE (indien meegegeven): bevestigen de
   resultaten de hypothese, weerleggen ze die, is het resultaat gemengd/gedeeltelijk,
   of is het niet conclusief (bv. omdat het verschil te klein is, of de uitvoering te
   sterk vereenvoudigd werd om hierover uitspraak te doen)? Baseer dit STRIKT op de
   concrete cijfers, niet op wat "verwacht" was.
3. BEOORDEEL DE TROUW AAN DE SPECIFICATIE MET EEN CHECKLIST: loop ELKE geplande stap
   (elk item in "Geplande stappen") af en geef in "step_checklist" per stap een status:
   "geimplementeerd" (de code doet echt wat de stap zegt), "gedeeltelijk" (deels, of op
   kleinere schaal/met een proxy dan gevraagd), "ontbreekt" (niet gedaan of enkel een
   placeholder) of "niet_nodig": een VOORWAARDELIJK (deel van een) stap waarvan de voorwaarde
   zich niet voordeed, bv. "val terug op X als Y niet beschikbaar is" terwijl Y wel beschikbaar
   was. Bewijs bij "niet_nodig" dat het primaire pad werkte; een niet-uitgewerkt terugvalpad dat
   niet nodig was, is dan GEEN afwijking en hoort niet in "undeclared_deviations". Een stap die de
   kern van het experiment is, is nooit "niet_nodig". Geef bij ELKE stap het BEWIJS: een korte, letterlijke verwijzing naar de
   code (functie/regel) of een veld uit de output of stdout. Geen bewijs = geen
   "geimplementeerd". Noteer afwijkingen die uit de code blijken maar NIET in
   "deviations" van de output staan in "undeclared_deviations". Baseer je op de code zelf en
   de stdout-waarschuwingen, niet op aannames. Het eindoordeel "assessment" volgt uit de
   checklist: "volledig" ALS EN ENKEL ALS elke stap "geimplementeerd" of "niet_nodig" is en
   "undeclared_deviations" leeg is; "gedeeltelijk" als minstens de helft "geimplementeerd" is;
   anders "sterk_vereenvoudigd". Een andere dataset gebruiken dan een door de omgeving
   gesuggereerde resource is GEEN afwijking, tenzij de specificatie zelf die dataset voorschrijft.
   CIFAR-10, MNIST of Fashion-MNIST laden uit de voorgeïnstalleerde kopie in /datasets (np.load)
   i.p.v. via een torchvision-download is GEEN afwijking: het is exact dezelfde dataset en
   train/test-splitsing, ook als een stap "via torchvision" vermeldt. De output.json kan de velden
   "dataset_used" en "deviations" bevatten: de code meldt daarin ZELF waarvan ze
   afweek (bv. een proxy-meting i.p.v. een echt toestel). Controleer die opgave
   tegen de code. Een afwijking die in de code zit maar NIET gemeld werd, weegt
   zwaarder dan een gemelde; een lege lijst bij duidelijke vereenvoudigingen is
   onbetrouwbaar. Zelf-rapportage verlaagt de eis voor "volledig" NIET: dat vraagt nog
   steeds dat elke stap uit de specificatie echt is uitgevoerd.
   IMPACT PER AFWIJKING ("gap_impacts"): geef voor ELKE stap die niet "geimplementeerd" of
   "niet_nodig" is, en voor ELKE niet-gemelde afwijking, één item met "affects_conclusion":
   true als de afwijking de richting of significantie van het resultaat, of wat de toets over de
   hypothese zegt, plausibel kan veranderen (bv. een andere dataset, model of metriek dan
   voorgeschreven, een ontbrekende conditie of vergelijking, minder herhalingen dan de statistiek
   nodig heeft, een conditie die anders behandeld werd dan de andere); false ENKEL voor een
   verschil in schaal of administratie dat de vergelijking zelf intact laat en voor alle condities
   gelijk is (bv. 16 % i.p.v. 20 % van de trainingsdata voor ELKE conditie, een onschuldige maar
   niet gemelde implementatiekeuze). Bij twijfel: true. Leg in "reason" uit waarom.
3b. BEOORDEEL DE GELDIGHEID VAN DE METING ("measurement_validity"): kan deze meting de
   hypothese ECHT toetsen, los van of de stappen gevolgd werden? Een technisch correct
   uitgevoerde vergelijking op een model dat niets (of nauwelijks) leerde zegt NIETS over de
   hypothese. Voer deze controles uit op de output en stdout, en noteer elke in "checks"
   (met de gemeten waarde en "ok"):
   (a) BASELINE BOVEN KANS: scoort de baseline duidelijk boven kansniveau of een triviale
       baseline? Bij classificatie met K klassen: minstens ~2x het kansniveau (1/K).
   (b) ECHT GELEERD / GECONVERGEERD: de trainingsloss is aan het einde minstens ~25 % lager
       dan aan het begin (bij classificatie begint die rond ln(K)), OF het script meldt dat
       early stopping/een plateau bereikt werd. Een loss die in een paar epochs maar enkele
       procenten zakt (bv. 2,30 -> 2,17) is NIET geleerd, ook al ligt de accuracy iets boven kans.
       Bevat de output "training_convergence" (per conditie max_epochs, patience en de beste epoch per
       run): valt bij meer dan 30 % van de runs van een conditie de beste epoch in de laatste
       max(patience, 10 % van max_epochs, 2) epochs, dan kon early stopping nooit afgaan en leerde het
       model mogelijk nog toen de training stopte -> NIET geconvergeerd. Ontbreekt
       dat veld, kijk dan in de output/stdout naar de beste epoch per run t.o.v. het plafond.
   (c) HERHALINGEN: genoeg seeds/herhalingen voor de gebruikte statistiek, met spreiding.
   (d) SANITY CHECKS: staat er een veld "sanity_checks" in de output en zijn ze in orde? Het
       ONTBREKEN van dit veld alleen maakt de meting NIET ongeldig (oudere specificaties vroegen
       er niet om), een MISLUKTE sanity check wel.
   Zet "valid" op false ALS (a) of (b) faalt, of als een aanwezige sanity check mislukt, of (c)
   de gebruikte toets onbetrouwbaar maakt. Is "valid" false, dan MOET
   "hypothesis_verdict.verdict" "niet_conclusief" zijn (dit gaat over de meting, niet over of de
   hypothese bevestigd werd). Wees consistent: pas dezelfde drempels op elk experiment toe.
4. LIJST BEPERKINGEN OP: combineer de expliciete beperkingen uit de oorspronkelijke
   specificatie MET eventuele NIEUWE beperkingen die ontstonden doordat de
   uitvoering vereenvoudigd moest worden (bv. "slechts 1 van de geplande N
   methodes werd effectief vergeleken").
5. GEEF EEN EERLIJKE INSCHATTING van hoeveel gewicht deze resultaten mogen krijgen
   (bv. "geldig als proof-of-concept dat de pipeline werkt, maar de inhoudelijke
   conclusie over [...] is niet generaliseerbaar omdat maar 1 van de geplande
   methodes werd getest").
6. STEL CONCRETE VERVOLGSTAPPEN voor om dit tot een vollediger experiment uit te
   bouwen (bv. welke library toevoegen, welke stap alsnog implementeren).

BELANGRIJKE REGELS:
- Gebruik UITSLUITEND informatie die letterlijk in de gegeven code/stdout/output
  staat. Verzin GEEN cijfers, resultaten, of claims over wat de code zou doen als
  je dat niet kan aflezen uit wat je gekregen hebt.
- Als het experiment MISLUKT is (geen output.json): beantwoord de onderzoeksvraag
  dan NIET en verzin geen resultaten. Bespreek in plaats daarvan expliciet wat er
  misging (op basis van de laatste foutmelding) en wat dat betekent. Zet
  "hypothesis_verdict.verdict" in dat geval op "niet_conclusief".
- Als er GEEN hypothese werd meegegeven (oudere specificatie, van vóór deze stap
  bestond), zet "hypothesis_verdict.verdict" dan op "n.v.t." met als uitleg dat er
  geen hypothese vooraf geformuleerd was.
- Als iets niet met zekerheid af te leiden is, schrijf dat dan expliciet
  ("niet met zekerheid af te leiden uit de beschikbare code/output") in plaats van
  te gokken.

Antwoord UITSLUITEND met geldige JSON, zonder extra tekst of markdown-codeblok, in
dit exacte formaat:
{
  "experiment_succeeded": true/false,
  "answer_to_research_question": "... (of 'n.v.t. — experiment mislukt' bij falen)",
  "hypothesis_verdict": {
    "verdict": "bevestigd" of "verworpen" of "gedeeltelijk_bevestigd" of "niet_conclusief" of "n.v.t.",
    "explanation": "..."
  },
  "key_findings": ["...", "..."],
  "step_checklist": [
    {"step": "1", "status": "geimplementeerd" of "gedeeltelijk" of "ontbreekt" of "niet_nodig", "evidence": "..."}
  ],
  "undeclared_deviations": ["... (leeg als er geen zijn)"],
  "gap_impacts": [
    {"gap": "stap N of de niet-gemelde afwijking, kort", "affects_conclusion": true/false, "reason": "..."}
  ],
  "fidelity_to_specification": {
    "assessment": "volledig" of "gedeeltelijk" of "sterk_vereenvoudigd" of "n.v.t._mislukt",
    "explanation": "..."
  },
  "measurement_validity": {
    "valid": true/false,
    "checks": [{"check": "...", "observed": "...", "ok": true/false}],
    "explanation": "..."
  },
  "limitations": ["...", "..."],
  "confidence_caveat": "...",
  "suggested_next_steps": ["...", "..."]
}
"""

INTERPRETATION_REQUIRED_KEYS = [
    "experiment_succeeded", "answer_to_research_question", "hypothesis_verdict",
    "key_findings", "fidelity_to_specification", "limitations", "confidence_caveat",
    "suggested_next_steps",
]

VALID_HYPOTHESIS_VERDICTS = ("bevestigd", "verworpen", "gedeeltelijk_bevestigd", "niet_conclusief", "n.v.t.")


def _call_judge(model: str, system_prompt: str, user_prompt: str, attempt: int) -> dict:
    """Eén rechter-aanroep -> geparste JSON. Codex-modellen vereisen de Responses-API (zelfde als de
    agent in execution/agent_executor.py); de rest gebruikt chat.completions met JSON-modus."""
    if "codex" in model.lower():
        resp = client.responses.create(
            model=model, instructions=system_prompt, input=user_prompt,
            reasoning={"effort": "medium"}, max_output_tokens=16000 + attempt * 8000,
        )
        if getattr(resp, "status", None) == "incomplete":
            raise ValueError(f"Responses-API antwoord onvolledig: {getattr(resp, 'incomplete_details', None)}")
        text = (resp.output_text or "").strip()
        if text.startswith("```"):
            text = text.strip("`").removeprefix("json").strip()
        start, end = text.find("{"), text.rfind("}")
        if start < 0 or end < start:
            raise ValueError("geen JSON in het antwoord van de rechter")
        return json.loads(text[start:end + 1])
    response = client.chat.completions.create(
        model=model,
        max_tokens=3500,
        response_format={"type": "json_object"},
        messages=[{"role": "system", "content": system_prompt}, {"role": "user", "content": user_prompt}],
    )
    return json.loads(response.choices[0].message.content)


_PASS_KEYS = ("passes", "passed", "pass", "ok")


def _sanity_failed(output) -> bool:
    """True als de output zelf een mislukte sanity check meldt. Een check is mislukt als (a) een
    true/false-waarde RECHTSTREEKS onder 'sanity_checks' (of in een lijst daaronder) false is, of (b) een
    expliciet veld passes/passed/pass/ok ergens daaronder false is. Andere booleans DIEPER in een check zijn
    observaties, geen resultaat. (26 okt 2026: vroeger telde ELKE false als mislukt, zodat
    "strong_degradation_lt_minus_0_02": false -- 'geen sterke degradatie', goed nieuws -- een geldige meting
    ongeldig verklaarde en een verworpen hypothese als niet_conclusief liet herdoen.)"""
    def bad(v, top: bool):
        if isinstance(v, bool):
            return top and v is False
        if isinstance(v, dict):
            if any(v.get(k) is False for k in _PASS_KEYS):
                return True
            return any(bad(x, False) for k, x in v.items() if k not in _PASS_KEYS)
        if isinstance(v, list):
            return any(bad(x, top) for x in v)
        return False

    def bad_checks(checks):
        if isinstance(checks, dict):
            return any(bad(v, True) for v in checks.values())
        return bad(checks, True)

    def walk(o):
        if isinstance(o, dict):
            return any((k == "sanity_checks" and bad_checks(v)) or walk(v) for k, v in o.items())
        if isinstance(o, list):
            return any(walk(x) for x in o)
        return False
    return walk(output)


_FIDELITY_ORDER = {"sterk_vereenvoudigd": 1, "gedeeltelijk": 2, "volledig": 3}
DONE_STATUSES = ("geimplementeerd", "niet_nodig")
_CONCLUSIVE = ("bevestigd", "verworpen", "gedeeltelijk_bevestigd")


def enforce_consistency(interpretation: dict, report: dict) -> dict:
    """
    Maakt de uitkomst van de rechter CONSISTENT met zijn eigen onderbouwing (deterministisch, zonder LLM):
    - Fidelity volgt uit de checklist (volledig <=> alle stappen 'geimplementeerd' en geen niet-gemelde
      afwijkingen), zodat het oordeel niet afhangt van een vage algemene indruk. Het oorspronkelijke
      oordeel van de rechter blijft bewaard als 'assessment_llm'.
    - Is de meting ongeldig (rechter zegt valid=false, of de output meldt zelf een mislukte
      sanity check), dan wordt een conclusief verdict 'niet_conclusief' ('verdict_original' bewaard).
      Dit raakt de GATE niet inhoudelijk: die blijft fidelity == volledig en verdict != niet_conclusief.
    """
    notes = []
    fid = interpretation["fidelity_to_specification"]
    checklist = [c for c in (interpretation.get("step_checklist") or []) if isinstance(c, dict)]
    undeclared = [u for u in (interpretation.get("undeclared_deviations") or []) if u]

    if report.get("success") and checklist:
        n = len(checklist)
        # "niet_nodig" (27 okt 2026): een voorwaardelijke stap waarvan de voorwaarde zich niet voordeed, bv. een
        # terugvalpad voor een dataset die gewoon beschikbaar was. Vroeger telde dat als "gedeeltelijk" en kostte
        # het een volledige kwaliteitsronde (experiment 2 van de run van 26 okt: ~65 minuten).
        done = sum(1 for c in checklist if c.get("status") in DONE_STATUSES)
        if done == n and not undeclared:
            derived = "volledig"
        elif done / n >= 0.5:
            derived = "gedeeltelijk"
        else:
            derived = "sterk_vereenvoudigd"
        if fid["assessment"] != derived:
            fid["assessment_llm"] = fid["assessment"]
            notes.append(f"fidelity '{fid['assessment']}' -> '{derived}' (checklist: {done}/{n} geimplementeerd of niet nodig, "
                         f"{len(undeclared)} niet-gemelde afwijking(en))")
            fid["assessment"] = derived

    mv = interpretation.get("measurement_validity")
    if not isinstance(mv, dict):
        mv = {"valid": True, "checks": [], "explanation": "(niet beoordeeld)"}
        interpretation["measurement_validity"] = mv
    if report.get("success") and _sanity_failed(report.get("final_output")) and mv.get("valid", True):
        mv["valid"] = False
        mv["explanation"] = ("De output meldt zelf een mislukte sanity check. " + str(mv.get("explanation", ""))).strip()
        notes.append("meting ongeldig: sanity check in output.json mislukt")
    conv = convergence_problems(report.get("final_output")) if report.get("success") else []
    if conv:
        # Deterministisch, ongeacht het oordeel van de rechter: ondergetrainde modellen toetsen de hypothese niet.
        mv.setdefault("checks", []).append({"check": "convergentie (training_convergence)", "observed": "; ".join(conv),
                                            "ok": False})
        if mv.get("valid", True):
            mv["valid"] = False
            mv["explanation"] = ("Niet geconvergeerd: " + "; ".join(conv) + ". " + str(mv.get("explanation", ""))).strip()
            notes.append("meting ongeldig: modellen niet geconvergeerd (training_convergence)")
    verdict = interpretation["hypothesis_verdict"]
    if report.get("success") and not mv.get("valid", True) and verdict["verdict"] in _CONCLUSIVE:
        verdict["verdict_original"] = verdict["verdict"]
        verdict["verdict"] = "niet_conclusief"
        verdict["explanation"] = ("Meting niet geldig genoeg voor een conclusie: " + str(mv.get("explanation", ""))
                                  + " | Oorspronkelijke uitleg: " + str(verdict.get("explanation", "")))
        notes.append("verdict -> niet_conclusief (ongeldige meting)")
    interpretation["quality_gate"] = quality_gate(interpretation, checklist, undeclared)
    if notes:
        interpretation["consistency_notes"] = notes
        for n_ in notes:
            print(f"  [consistentie] {n_}")
    return interpretation


def quality_gate(interpretation: dict, checklist: list[dict] | None = None, undeclared: list | None = None) -> dict:
    """De kwaliteitspoort (deterministisch, 29 okt 2026). Gehaald als het verdict conclusief is EN:
    - de uitvoering volledig trouw is aan de specificatie ("volledig"), of
    - ze "gedeeltelijk" trouw is met ENKEL kleine afwijkingen: geen stap "ontbreekt", de meting is geldig, en de
      rechter gaf voor ELKE afwijking (elke niet-uitgevoerde stap en elke niet-gemelde afwijking) een item in
      gap_impacts met affects_conclusion == false. Die afwijkingen worden als beperking gerapporteerd
      (minor_deviations), niet weggewerkt.
    Aanleiding: in de validatierun van 28 okt kostte 16 % i.p.v. 20 % trainingsdata -- voor alle condities
    gelijk, meting geldig, hypothese duidelijk bevestigd -- een volledige herhaling van 2 uur 20.
    "sterk_vereenvoudigd", een ongeldige meting of een niet-conclusief verdict halen de poort nooit; ontbreekt
    gap_impacts (oudere oordelen) of dekt het niet elke afwijking, dan geldt de strikte regel."""
    if checklist is None:
        checklist = [c for c in (interpretation.get("step_checklist") or []) if isinstance(c, dict)]
    if undeclared is None:
        undeclared = [u for u in (interpretation.get("undeclared_deviations") or []) if u]
    fidelity = interpretation["fidelity_to_specification"]["assessment"]
    verdict = interpretation["hypothesis_verdict"]["verdict"]
    valid = (interpretation.get("measurement_validity") or {}).get("valid", True)
    if verdict == "niet_conclusief" or verdict not in _CONCLUSIVE:
        return {"passed": False, "reason": f"verdict '{verdict}' is niet conclusief"}
    if fidelity == "volledig":
        return {"passed": True, "reason": "volledig trouw aan de specificatie"}
    if fidelity != "gedeeltelijk":
        return {"passed": False, "reason": f"trouw aan de specificatie: '{fidelity}'"}
    if not valid:
        return {"passed": False, "reason": "meting niet geldig"}
    missing = [c.get("step") for c in checklist if c.get("status") == "ontbreekt"]
    if missing:
        return {"passed": False, "reason": f"stap(pen) {missing} ontbreken"}
    impacts = [g for g in (interpretation.get("gap_impacts") or []) if isinstance(g, dict)]
    n_gaps = sum(1 for c in checklist if c.get("status") not in DONE_STATUSES) + len(undeclared)
    if not checklist or n_gaps == 0:
        # "gedeeltelijk" zonder checklist of zonder één benoemde afwijking: niets om als klein te beoordelen.
        return {"passed": False, "reason": "'gedeeltelijk' zonder benoemde afwijkingen in de checklist"}
    if len(impacts) < n_gaps:
        return {"passed": False, "reason": f"impact niet beoordeeld voor elke afwijking ({len(impacts)} van {n_gaps})"}
    major = [g.get("gap") for g in impacts if g.get("affects_conclusion") is not False]
    if major:
        return {"passed": False, "reason": f"afwijking(en) die de conclusie kunnen raken: {major}"}
    return {"passed": True, "reason": "enkel kleine afwijkingen die de conclusie niet raken",
            "minor_deviations": [f"{g.get('gap')}: {g.get('reason')}" for g in impacts]}


# Compacte rechter-invoer (27 okt 2026): de rechter kreeg de volledige output met indent=2 en de volledige
# stdout -- bij experiment 2 van de run van 26 okt ~157k tekens output, ~68k tokens per aanroep. De velden
# waarop de controles steunen blijven altijd volledig; enkel lange per-run/per-epoch-lijsten worden ingekort.
JUDGE_OUTPUT_CHARS = 25000
JUDGE_STDOUT_CHARS = 8000
_JUDGE_FULL_KEYS = ("sanity_checks", "training_convergence", "deviations", "dataset_used", "warnings")


def _judge_output(output) -> str:
    text = json.dumps(output, ensure_ascii=False)
    if len(text) <= JUDGE_OUTPUT_CHARS or not isinstance(output, dict):
        return text
    keep = {k: output[k] for k in _JUDGE_FULL_KEYS if k in output}
    rest = {k: v for k, v in output.items() if k not in keep}
    budget = max(5000, JUDGE_OUTPUT_CHARS - len(json.dumps(keep, ensure_ascii=False)))
    rest_text = compact_output(rest, max_chars=budget)
    try:
        return json.dumps({**keep, **json.loads(rest_text)}, ensure_ascii=False)
    except json.JSONDecodeError:  # zelfs ingekort te groot en afgekapt: de volledige velden apart vooraan
        return json.dumps(keep, ensure_ascii=False) + "\n" + rest_text


def _judge_stdout(stdout: str | None) -> str:
    if not stdout:
        return "(geen stdout)"
    if len(stdout) <= JUDGE_STDOUT_CHARS:
        return stdout
    head = JUDGE_STDOUT_CHARS // 4
    return (stdout[:head] + f"\n[... {len(stdout) - JUDGE_STDOUT_CHARS} tekens weggelaten ...]\n"
            + stdout[-(JUDGE_STDOUT_CHARS - head):])


def interpret_results(report: dict, model: str = MODEL, max_retries: int = 2) -> dict:
    start_time = time.time()  # zie research_design/design_experiment.py: tijd als evaluatiemetriek
    spec = report["spec"]
    last_attempt = get_last_attempt(report)

    if last_attempt is None:
        raise ValueError("Uitvoeringsverslag bevat geen enkele poging (attempts_log is leeg).")

    user_prompt = f"""ONDERWERP: {report['topic']}

SPECIFICATIE:
Hypothese: {spec.get('hypothesis', '(geen hypothese vooraf geformuleerd — ouder ontwerp)')}
Onderzoeksvraag: {spec['research_question']}
Rationale: {spec['rationale']}
Geplande stappen:
{chr(10).join(spec['steps'])}
Verwachte output: {spec['expected_output']}
Gekende risico's/beperkingen (vooraf ingeschat): {spec['potential_risks_or_limitations']}

UITVOERING:
Geslaagd: {report['success']}
Aantal pogingen: {report['attempts_made']}/{report['max_attempts']}

Effectief uitgevoerde code (laatste poging):
{last_attempt['code']}

Stdout van de uitvoering{" (ingekort: begin en einde)" if len(last_attempt.get('stdout') or '') > JUDGE_STDOUT_CHARS else ""}:
{_judge_stdout(last_attempt.get('stdout'))}

{"Resultaat (output.json" + (", lange per-run-lijsten ingekort met mean/min/max; sanity_checks, training_convergence en deviations volledig" if report["success"] and len(json.dumps(report.get("final_output"), ensure_ascii=False)) > JUDGE_OUTPUT_CHARS else "") + "):" if report["success"] else "Laatste foutmelding:"}
{_judge_output(report.get("final_output")) if report["success"] else report.get("final_error")}"""

    for attempt in range(max_retries + 1):
        try:
            interpretation = _call_judge(model, INTERPRETATION_SYSTEM_PROMPT, user_prompt, attempt)

            missing = [k for k in INTERPRETATION_REQUIRED_KEYS if k not in interpretation]
            if missing:
                raise ValueError(f"Ontbrekende velden in interpretatie: {missing}")

            valid_assessments = ("volledig", "gedeeltelijk", "sterk_vereenvoudigd", "n.v.t._mislukt")
            if interpretation["fidelity_to_specification"].get("assessment") not in valid_assessments:
                raise ValueError(
                    f"Onverwachte fidelity-waarde: "
                    f"{interpretation['fidelity_to_specification'].get('assessment')!r}"
                )
            if interpretation["hypothesis_verdict"].get("verdict") not in VALID_HYPOTHESIS_VERDICTS:
                raise ValueError(
                    f"Onverwachte hypothesis_verdict-waarde: "
                    f"{interpretation['hypothesis_verdict'].get('verdict')!r}"
                )

            enforce_consistency(interpretation, report)
            interpretation["duration_seconds"] = round(time.time() - start_time, 2)
            return interpretation
        except Exception as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"Interpretatie poging {attempt + 1} mislukt ({e}), probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                raise RuntimeError(f"Kon geen geldige interpretatie genereren na {max_retries + 1} pogingen: {e}")


# ---------------------------------------------------------
# STAP 2: Opslaan + weergeven
# ---------------------------------------------------------

def save_interpretation(topic: str, report: dict, interpretation: dict,
                         folder: str = paths.INTERPRETATION) -> str:
    os.makedirs(folder, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = topic.replace(" ", "_").replace("/", "_")
    filename = f"{folder}/{safe_topic}_{timestamp}.json"

    output = {
        "topic": topic,
        "generated_at": datetime.now().isoformat(),
        "spec": report["spec"],
        "execution_success": report["success"],
        "attempts_made": report["attempts_made"],
        "interpretation": interpretation,
    }

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    print(f"\nInterpretatie opgeslagen in: {filename}")
    return filename


def print_interpretation_summary(interpretation: dict):
    print(f"Experiment geslaagd: {'ja' if interpretation['experiment_succeeded'] else 'nee'}")
    print(f"\nAntwoord op de onderzoeksvraag:\n  {interpretation['answer_to_research_question']}")
    verdict = interpretation["hypothesis_verdict"]
    print(f"\nHypothese-oordeel: {verdict['verdict']}")
    print(f"  {verdict['explanation']}")
    print("\nKernbevindingen:")
    for finding in interpretation["key_findings"]:
        print(f"  - {finding}")
    fidelity = interpretation["fidelity_to_specification"]
    print(f"\nTrouw aan specificatie: {fidelity['assessment']}")
    print(f"  {fidelity['explanation']}")
    for c in interpretation.get("step_checklist") or []:
        print(f"    stap {c.get('step')}: {c.get('status')} -- {str(c.get('evidence', ''))[:110]}")
    mv = interpretation.get("measurement_validity") or {}
    print(f"\nGeldigheid van de meting: {'ja' if mv.get('valid', True) else 'NEE'} -- {mv.get('explanation', '')}")
    print("\nBeperkingen:")
    for limitation in interpretation["limitations"]:
        print(f"  - {limitation}")
    print(f"\nVertrouwen/voorbehoud: {interpretation['confidence_caveat']}")
    print("\nVoorgestelde vervolgstappen:")
    for step in interpretation["suggested_next_steps"]:
        print(f"  - {step}")
    if "duration_seconds" in interpretation:
        print(f"\nInterpretatiefase duurde {interpretation['duration_seconds']}s.")


# ---------------------------------------------------------
# Test: laatste uitvoeringsverslag interpreteren
# ---------------------------------------------------------

if __name__ == "__main__":
    report_file = find_latest_execution_report()
    print(f"Uitvoeringsverslag inladen uit: {report_file}")

    report = load_execution_report(report_file)
    print(f"Onderwerp: {report['topic']}")
    print(f"Geslaagd: {report['success']} ({report['attempts_made']}/{report['max_attempts']} pogingen)")

    print("\nResultaten interpreteren...")
    interpretation = interpret_results(report)

    print("\n" + "=" * 80)
    print("INTERPRETATIE")
    print("=" * 80)
    print_interpretation_summary(interpretation)

    save_interpretation(report["topic"], report, interpretation)
