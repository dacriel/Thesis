import os
import sys
import json
import time
import glob
from datetime import datetime
from dotenv import load_dotenv

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from llm_providers import get_client_and_model  # noqa: E402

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

def find_latest_execution_report(folder: str = "execution/output") -> str:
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
3. BEOORDEEL DE TROUW AAN DE SPECIFICATIE: vergelijk de geplande "steps" met wat de
   uitgevoerde code ECHT deed. Werd alles geïmplementeerd, of werd er iets
   weggelaten/vereenvoudigd (bv. door een ontbrekende library, een timeout, of een
   bewuste keuze van de code-generator)? Baseer dit op de code zelf en de
   stdout-waarschuwingen, niet op aannames. De output.json kan de velden
   "dataset_used" en "deviations" bevatten: de code meldt daarin ZELF waarvan ze
   afweek (bv. een proxy-meting i.p.v. een echt toestel). Controleer die opgave
   tegen de code. Een afwijking die in de code zit maar NIET gemeld werd, weegt
   zwaarder dan een gemelde; een lege lijst bij duidelijke vereenvoudigingen is
   onbetrouwbaar. Zelf-rapportage verlaagt de eis voor "volledig" NIET: dat vraagt nog
   steeds dat elke stap uit de specificatie echt is uitgevoerd.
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
  "fidelity_to_specification": {
    "assessment": "volledig" of "gedeeltelijk" of "sterk_vereenvoudigd" of "n.v.t._mislukt",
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

Stdout van de uitvoering:
{last_attempt.get('stdout') or '(geen stdout)'}

{"Resultaat (output.json):" if report["success"] else "Laatste foutmelding:"}
{json.dumps(report.get("final_output"), ensure_ascii=False, indent=2) if report["success"] else report.get("final_error")}"""

    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                max_tokens=1500,
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": INTERPRETATION_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
            )
            interpretation = json.loads(response.choices[0].message.content)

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
                         folder: str = "interpretation/output") -> str:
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
