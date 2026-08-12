import os
import sys
import json
import time
from datetime import datetime
from dotenv import load_dotenv
from openai import OpenAI

# Zie interpretation/interpret_results.py voor waarom dit nodig is: de Windows-
# console-encoding kan anders crashen op bepaalde Unicode-tekens in AI-tekst.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


# ---------------------------------------------------------
# STAP 1: Ontwerp-agent — bedenkt een concreet, haalbaar experiment
# ---------------------------------------------------------
# Dit is enkel de ONTWERP-stap: de agent schrijft geen code en voert niets uit.
# De output is een gestructureerd plan dat een latere uitvoerings-agent zal omzetten
# in effectief uit te voeren code.

DESIGN_SYSTEM_PROMPT = """Je bent een ervaren onderzoeksmethodoloog die, gegeven een
CS-onderzoeksonderwerp, een concreet en HAALBAAR experiment ontwerpt om er kwalitatief
onderzoek naar te doen. Je ontwerp wordt in een latere fase (door een aparte
uitvoerings-agent) omgezet in effectief uit te voeren code — jij hoeft dus GEEN code
te schrijven, enkel een concreet, uitvoerbaar PLAN.

Het onderwerp kan uit eender welk deelgebied van computerwetenschappen komen: machine
learning/NLP, algoritmes, systemen, security, databases, netwerken, enz. Niet elk
onderwerp leent zich tot "een model op een dataset benchmarken" — denk na over wat
voor soort experiment dit SPECIFIEKE onderwerp het beste dient.

TER INSPIRATIE — mogelijke soorten experimenten (je hoeft je hier niet strikt aan te
houden; kies, combineer, of bedenk een eigen variant naargelang wat het beste past):
1. IMPLEMENTATIE + EMPIRISCHE METING: een methode/algoritme zelf implementeren en iets
   concreets meten (tijd, geheugen, nauwkeurigheid, doorvoer, ...).
2. COMPARATIEVE BENCHMARKING: bestaande aanpakken/modellen/methodes vergelijken op een
   zelfgekozen testomgeving of dataset.
3. SIMULATIE/SYNTHETISCH EXPERIMENT: zelf testgevallen of scenario's genereren
   (bijvoorbeeld als er geen goede bestaande dataset is) en een methode daarop testen.
4. ABLATIE/VARIATIE-EXPERIMENT: een bestaande aanpak nemen en systematisch een
   onderdeel wegnemen of aanpassen om het effect te meten.

HARDE BEPERKINGEN — dit experiment moet:
- Uitvoerbaar zijn binnen een paar minuten tot MAXIMAAL een paar uur compute, op een
  gewone laptop of één losse cloud-omgeving (bv. één notebook-instance of één VM).
- GEEN grootschalige training vereisen, en GEEN gespecialiseerde hardware zoals
  meerdere GPU's, TPU's, of clusters. Lijkt het onderwerp op het eerste gezicht zoiets
  te vergen (bv. een nieuw taalmodel trainen), ontwerp dan een KLEINSCHALIGERE variant
  die wél haalbaar is (bv. een klein bestaand model fine-tunen op een kleine subset,
  of het concept demonstreren op een miniversie van het probleem) in plaats van het
  experiment te schrappen.
- VOLLEDIG uitvoerbaar zijn door een geautomatiseerd systeem, ZONDER enige
  tussenkomst van een mens op enig moment tijdens de uitvoering. Geen stap mag
  steunen op menselijke annotatie, menselijke beoordeling/evaluatie, handmatige
  verificatie, of expertoordeel. Als een stap normaal gesproken door een mens zou
  gebeuren (bv. "een annotator beoordeelt de output", "handmatig verifiëren"),
  vervang deze dan door een volledig automatisch alternatief — bijvoorbeeld: gebruik
  een bestaande, reeds gelabelde publieke dataset in plaats van zelf te annoteren, of
  gebruik een ander taalmodel als geautomatiseerde evaluator/rechter in plaats van
  een menselijke beoordelaar.

BELANGRIJKE REGELS:
- Wees expliciet en concreet: vage stappen zoals "analyseer de resultaten" zijn niet
  bruikbaar voor een latere uitvoerings-agent. Elke stap moet iets zijn dat
  daadwerkelijk uit te voeren is, EN daadwerkelijk uitvoerbaar door code/een AI-model,
  niet door een mens.
- Als je onzeker bent over de haalbaarheid van een onderdeel (bv. of een geschikte
  dataset/tool echt bestaat, of de compute-tijd realistisch is), zeg dat dan EXPLICIET
  in "estimated_feasibility" of "potential_risks_or_limitations" — doe niet overdreven
  zelfverzekerd.
- Verzin geen specifieke datasets, tools of libraries waarvan je niet redelijk zeker
  bent dat ze bestaan en geschikt zijn. Twijfel je, beschrijf dan het SOORT tool/
  dataset dat nodig is in plaats van een mogelijk niet-bestaande specifieke naam te
  verzinnen.
- Als je twijfelt of een stap menselijke tussenkomst vereist, ga er dan van uit van
  wel, en herwerk de stap tot een volledig automatisch alternatief voor je antwoordt.
  - Als je experiment steunt op een EXTERNE dataset, tool, of library waarvan je niet
  volledig zeker bent dat die bestaat, publiek toegankelijk is, en geschikt is voor
  het doel dat je beschrijft: voeg dan als EERSTE stap in "steps" een expliciete
  verificatiestap toe (bv. "1. Verifieer dat een dataset met [kenmerken] bestaat op
  [type bron, bv. Hugging Face/Papers With Code]; indien niet gevonden, val terug op
  [concreet automatisch alternatief]"). Neem het bestaan of de geschiktheid van een
  externe bron NOOIT zomaar aan zonder dit expliciet als stap te benoemen.
- Controleer of elke tool die je noemt ook echt het beoogde doel dient. Een tool
  bedoeld om een kwetsbaarheid actief te misbruiken/aan te vallen (bv. een
  penetratietesttool) is NIET hetzelfde als een tool om iets te detecteren of te
  classificeren — verwar deze niet met elkaar. Vermeld bij twijfel expliciet in
  "potential_risks_or_limitations" dat de geschiktheid van een genoemde tool nog
  geverifieerd moet worden.
- Als een experiment zowel "iets genereren" (bv. tekst laten produceren door een
  taalmodel) als "iets beoordelen/detecteren" (bv. classificeren of dat gegenereerde
  resultaat correct/hallucinerend/aanvallend is) vereist, beschrijf deze dan als
  TWEE DUIDELIJK GESCHEIDEN stappen met elk hun eigen concreet middel (bv. "model X
  genereert de tekst" gevolgd door "apart classificatiemodel Y beoordeelt de tekst"),
  in plaats van te suggereren dat één en hetzelfde model/aanroep beide doet.

Antwoord UITSLUITEND met geldige JSON, zonder extra tekst of markdown-codeblok, in dit
exacte formaat:
{
  "topic": "...",
  "experiment_type": "...",
  "research_question": "...",
  "rationale": "...",
  "required_tools_or_libraries": ["...", "..."],
  "steps": ["1. ...", "2. ...", "..."],
  "expected_output": "...",
  "estimated_feasibility": "...",
  "potential_risks_or_limitations": "..."
}
"""

REQUIRED_KEYS = [
    "topic", "experiment_type", "research_question", "rationale",
    "required_tools_or_libraries", "steps", "expected_output",
    "estimated_feasibility", "potential_risks_or_limitations",
]


def design_experiment(topic: str, model: str = "gpt-4o", max_retries: int = 2) -> dict:
    user_prompt = f"""Onderzoeksonderwerp: {topic}

Ontwerp een concreet, haalbaar experiment voor dit onderwerp volgens de instructies
uit de systeemprompt."""

    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                max_tokens=1500,
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": DESIGN_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
            )
            spec = json.loads(response.choices[0].message.content)

            missing = [k for k in REQUIRED_KEYS if k not in spec]
            if missing:
                raise ValueError(f"Ontbrekende velden in output: {missing}")

            spec["topic"] = topic  # zeker het originele onderwerp, geen parafrase van het model
            return spec
        except Exception as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"Experiment-ontwerp poging {attempt + 1} mislukt ({e}), probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                raise RuntimeError(f"Kon geen geldig experiment-ontwerp genereren na {max_retries + 1} pogingen: {e}")


# ---------------------------------------------------------
# STAP 1b: Validatie — een aparte, gefocuste check op de specificatie
# ---------------------------------------------------------
# Zelfde gedachte als check_hallucination() in literature_study.py: alle regels in
# één grote ontwerp-prompt proppen wordt niet altijd perfect nageleefd. Een aparte,
# gefocuste validatiestap die de output achteraf toetst werkt betrouwbaarder.

VALIDATION_SYSTEM_PROMPT = """Je krijgt een experiment-specificatie (JSON) die
door een andere AI-agent is opgesteld. Controleer deze GRONDIG en INDIVIDUEEL
tegen elk van de volgende criteria.

CRITERIA:
1. GEEN MENSELIJKE TUSSENKOMST: bevat een van de "steps" een taak die een mens
   zou moeten uitvoeren (annoteren, handmatig beoordelen, verifiëren, labelen)?
2. HAALBAARHEID: vereist het experiment grootschalige training, gespecialiseerde
   hardware (meerdere GPU's/TPU's/clusters), of significant meer dan enkele uren
   compute op een gewone laptop/losse cloud-omgeving?
3. EXTERNE AFHANKELIJKHEDEN GEVERIFIEERD: als het experiment steunt op een
   externe dataset/tool/library, bevat de eerste stap een expliciete verificatie
   of die bestaat/geschikt is, met een concreet automatisch terugvalplan indien
   niet?
4. TOOL-DOEL-MATCH: dient elke genoemde tool ook echt het beoogde doel (bv. geen
   aanvalstool ingezet als detectietool)?
5. GENERATIE VS. DETECTIE GESCHEIDEN: als het experiment zowel iets moet
   genereren als iets moet beoordelen/classificeren, zijn dit duidelijk
   gescheiden stappen met elk een eigen concreet middel?
6. CONCREETHEID: is elke stap specifiek genoeg om direct om te zetten in uit te
   voeren code, zonder verdere interpretatie nodig?

Beoordeel elk criterium individueel en eerlijk (twijfel bij een criterium betekent
dat het niet voldoet: zet "passes" op false), maar bepaal "overall_verdict" volgens
onderstaande PRIORITEIT — niet alle criteria wegen even zwaar:
- KERNCRITERIA (harde eis, NOOIT laten falen): criterion_1_no_human,
  criterion_2_feasibility, criterion_4_tool_purpose_match. Faalt hier één van?
  Dan is "overall_verdict" ALTIJD "NEEDS_REVISION".
- KWALITEITSCRITERIA (best effort, geen blokkade): criterion_3_external_deps_verified,
  criterion_5_generation_detection_separated, criterion_6_concreteness. Als alle
  kerncriteria slagen, en van deze drie faalt er hooguit ÉÉN, zet "overall_verdict"
  dan toch op "APPROVED" (vermeld de tekortkoming in "revision_suggestions" als
  optionele verbetering, niet als blokkerend probleem). Falen er TWEE of meer van
  deze drie tegelijk, dan pas "NEEDS_REVISION".

Antwoord in dit exacte JSON-formaat:
{
  "criterion_1_no_human": {"passes": true/false, "explanation": "..."},
  "criterion_2_feasibility": {"passes": true/false, "explanation": "..."},
  "criterion_3_external_deps_verified": {"passes": true/false, "explanation": "..."},
  "criterion_4_tool_purpose_match": {"passes": true/false, "explanation": "..."},
  "criterion_5_generation_detection_separated": {"passes": true/false, "explanation": "..."},
  "criterion_6_concreteness": {"passes": true/false, "explanation": "..."},
  "overall_verdict": "APPROVED" of "NEEDS_REVISION",
  "revision_suggestions": "Als NEEDS_REVISION: concrete suggesties om de
    specificatie te verbeteren. Als APPROVED: 'n.v.t.'"
}
"""

VALIDATION_REQUIRED_KEYS = [
    "criterion_1_no_human", "criterion_2_feasibility", "criterion_3_external_deps_verified",
    "criterion_4_tool_purpose_match", "criterion_5_generation_detection_separated",
    "criterion_6_concreteness", "overall_verdict", "revision_suggestions",
]


def validate_experiment_design(spec: dict, model: str = "gpt-4o", max_retries: int = 2) -> dict:
    user_prompt = f"""Experiment-specificatie om te controleren:

{json.dumps(spec, ensure_ascii=False, indent=2)}"""

    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                max_tokens=1200,
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": VALIDATION_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
            )
            result = json.loads(response.choices[0].message.content)

            missing = [k for k in VALIDATION_REQUIRED_KEYS if k not in result]
            if missing:
                raise ValueError(f"Ontbrekende velden in validatieresultaat: {missing}")
            if result["overall_verdict"] not in ("APPROVED", "NEEDS_REVISION"):
                raise ValueError(f"Onverwachte overall_verdict-waarde: {result['overall_verdict']!r}")

            return result
        except Exception as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"Validatie poging {attempt + 1} mislukt ({e}), probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                raise RuntimeError(f"Kon experiment-ontwerp niet valideren na {max_retries + 1} pogingen: {e}")


# ---------------------------------------------------------
# STAP 1c: Herziening — de afgekeurde onderdelen gericht bijsturen
# ---------------------------------------------------------

REVISION_SYSTEM_PROMPT = """Je bent dezelfde ervaren onderzoeksmethodoloog als voorheen.
Je krijgt een experiment-specificatie die je eerder hebt opgesteld, samen met concrete
verbetersuggesties van een aparte validatiestap.

Je taak: herwerk de specificatie om de genoemde problemen op te lossen. Behoud wat al
wel goed was — herschrijf NIET het volledige experiment vanaf nul, pas enkel aan wat
nodig is.

PRIORITEIT (niet alle problemen wegen even zwaar):
- KERNCRITERIA — ALTIJD volledig oplossen, geen compromis: geen menselijke
  tussenkomst, haalbaar op een gewone laptop (geen grootschalige training/
  gespecialiseerde hardware), en tool-doel-match.
- KWALITEITSCRITERIA — best effort, mag niet ten koste gaan van de kerncriteria:
  externe afhankelijkheden verifiëren met terugvalplan, generatie/detectie
  scheiden, concrete stappen. Als een suggestie over zo'n kwaliteitscriterium
  gaat, los ze redelijk op maar riskeer er geen kernregel mee.

TWEE VEELVOORKOMENDE VALKUILEN:
1. Bij het oplossen van een externe-afhankelijkheid-opmerking: scan de VOLLEDIGE
   specificatie op ALLE genoemde datasets/tools/libraries (ook nieuwe die je in
   deze of een vorige ronde zelf toevoegde), en zorg dat ze STAP 1 verificatie +
   terugvalplan hebben — niet enkel de ene uit de suggestie.
2. Controleer na je wijziging dat je geen kerncriterium hebt laten regresseren.

Antwoord UITSLUITEND met geldige JSON in exact hetzelfde formaat als de originele
specificatie, zonder extra tekst of markdown-codeblok:
{
  "topic": "...",
  "experiment_type": "...",
  "research_question": "...",
  "rationale": "...",
  "required_tools_or_libraries": ["...", "..."],
  "steps": ["1. ...", "2. ...", "..."],
  "expected_output": "...",
  "estimated_feasibility": "...",
  "potential_risks_or_limitations": "..."
}
"""


def revise_experiment_design(topic: str, spec: dict, validation_result: dict,
                              model: str = "gpt-4o", max_retries: int = 2) -> dict:
    user_prompt = f"""Onderzoeksonderwerp: {topic}

Huidige (afgekeurde) specificatie:
{json.dumps(spec, ensure_ascii=False, indent=2)}

Validatieresultaat:
{json.dumps(validation_result, ensure_ascii=False, indent=2)}

Herwerk de specificatie specifiek op basis van "revision_suggestions" hierboven."""

    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                max_tokens=1500,
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": REVISION_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
            )
            revised = json.loads(response.choices[0].message.content)

            missing = [k for k in REQUIRED_KEYS if k not in revised]
            if missing:
                raise ValueError(f"Ontbrekende velden in herziene specificatie: {missing}")

            revised["topic"] = topic
            return revised
        except Exception as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"Herziening poging {attempt + 1} mislukt ({e}), probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                raise RuntimeError(f"Kon specificatie niet herzien na {max_retries + 1} pogingen: {e}")


# ---------------------------------------------------------
# STAP 1d: Orchestratie — ontwerp -> valideer -> (indien nodig) herzie -> valideer
# ---------------------------------------------------------

def design_and_validate_experiment(topic: str, max_revision_rounds: int = 2) -> dict:
    """
    Roept design_experiment() aan voor een eerste versie, valideert die, en herziet
    indien nodig tot max_revision_rounds keer. Houdt het VOLLEDIGE proces bij (elke
    poging + elk validatieresultaat) — waardevol om achteraf te zien hoeveel
    correctierondes het systeem nodig had.
    """
    print(f"Eerste ontwerp genereren voor: {topic}")
    spec = design_experiment(topic)

    process_log = []
    round_num = 0

    while True:
        print(f"Ronde {round_num}: specificatie valideren...")
        validation = validate_experiment_design(spec)
        process_log.append({"round": round_num, "spec": spec, "validation": validation})
        print(f"  -> overall_verdict: {validation['overall_verdict']}")

        if validation["overall_verdict"] == "APPROVED":
            return {
                "topic": topic,
                "final_spec": spec,
                "final_validation": validation,
                "rounds_needed": round_num,
                "fully_approved": True,
                "process_log": process_log,
            }

        if round_num >= max_revision_rounds:
            print(f"WAARSCHUWING: max_revision_rounds ({max_revision_rounds}) bereikt "
                  f"zonder APPROVED-verdict. De laatste versie wordt teruggegeven, maar "
                  f"is NIET volledig goedgekeurd — bekijk 'revision_suggestions' in het "
                  f"laatste validatieresultaat.")
            return {
                "topic": topic,
                "final_spec": spec,
                "final_validation": validation,
                "rounds_needed": round_num,
                "fully_approved": False,
                "process_log": process_log,
            }

        print(f"  Suggesties: {validation['revision_suggestions']}")
        print("  Specificatie herzien...")
        spec = revise_experiment_design(topic, spec, validation)
        round_num += 1


# ---------------------------------------------------------
# STAP 2: Opslaan + weergeven
# ---------------------------------------------------------

def save_design(spec: dict, folder: str = "research_design/output") -> str:
    os.makedirs(folder, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = spec["topic"].replace(" ", "_").replace("/", "_")
    filename = f"{folder}/{safe_topic}_{timestamp}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(spec, f, indent=2, ensure_ascii=False)

    print(f"Experiment-ontwerp opgeslagen in: {filename}")
    return filename


def print_design_summary(spec: dict):
    print(f"Onderwerp: {spec['topic']}")
    print(f"Experiment-type: {spec['experiment_type']}")
    print(f"Onderzoeksvraag: {spec['research_question']}")
    print(f"Rationale: {spec['rationale']}")
    print(f"Benodigde tools/libraries: {', '.join(spec['required_tools_or_libraries'])}")
    print("Stappen:")
    for step in spec["steps"]:
        print(f"  {step}")
    print(f"Verwachte output: {spec['expected_output']}")
    print(f"Haalbaarheid: {spec['estimated_feasibility']}")
    print(f"Risico's/beperkingen: {spec['potential_risks_or_limitations']}")


# ---------------------------------------------------------
# STAP 3: Logging van het volledige ontwerp+validatieproces
# ---------------------------------------------------------

def save_validation_process(topic: str, process_result: dict, folder: str = "research_design/output") -> str:
    os.makedirs(folder, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = topic.replace(" ", "_").replace("/", "_")
    filename = f"{folder}/{safe_topic}_validated_{timestamp}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(process_result, f, indent=2, ensure_ascii=False)

    print(f"Volledig ontwerp+validatieproces opgeslagen in: {filename}")
    return filename


# ---------------------------------------------------------
# Test met 3 uiteenlopende CS-onderwerpen
# ---------------------------------------------------------

if __name__ == "__main__":
    test_topics = [
        "hallucination detection in large language models",  # ML/NLP
        "graph coloring algorithm optimization",              # algoritmes
        "SQL injection detection techniques",                 # security
    ]

    for topic in test_topics:
        print("=" * 80)
        print(f"ONDERWERP: {topic}")
        print("=" * 80)

        result = design_and_validate_experiment(topic)

        print()
        print(f"Revisierondes nodig: {result['rounds_needed']}")
        print(f"Volledig goedgekeurd: {'ja' if result['fully_approved'] else 'nee'}")
        print(f"Uiteindelijk overall_verdict: {result['final_validation']['overall_verdict']}")
        print()
        print_design_summary(result["final_spec"])

        save_validation_process(topic, result)
        print()
