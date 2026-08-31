import os
import sys
import json
import time
import glob
import shutil
from datetime import datetime
from dotenv import load_dotenv
from openai import OpenAI

# Zie interpretation/interpret_results.py voor waarom dit nodig is: de Windows-
# console-encoding kan anders crashen op bepaalde Unicode-tekens in AI-tekst.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODEL = "gpt-4o"


# ---------------------------------------------------------
# STAP 0: Bronmateriaal inladen (per onderwerp)
# ---------------------------------------------------------
# Drie bronnen, elk optioneel — als er iets ontbreekt, wordt dat expliciet
# vermeld i.p.v. te doen alsof de bron er is:
#   - execution/output/*.json       -> nodig voor Method (wat werd ontworpen/
#                                       uitgevoerd, met welke tools/data)
#   - interpretation/output/*.json  -> nodig voor Results en Discussion
#   - data/chapters/*.md            -> nodig voor Discussion (literatuurcontext)

def _safe_topic(topic: str) -> str:
    return topic.replace(" ", "_").replace("/", "_")


def find_latest_file(folder: str, topic: str, extension: str) -> str | None:
    safe_topic = _safe_topic(topic)
    files = glob.glob(os.path.join(folder, f"{safe_topic}_*{extension}"))
    if not files:
        return None
    return max(files, key=os.path.getmtime)


def load_source_materials(topic: str) -> dict:
    execution_path = find_latest_file("execution/output", topic, ".json")
    interpretation_path = find_latest_file("interpretation/output", topic, ".json")
    literature_path = find_latest_file("data/chapters", topic, ".md")

    execution_report = None
    if execution_path:
        with open(execution_path, encoding="utf-8") as f:
            execution_report = json.load(f)

    interpretation_report = None
    if interpretation_path:
        with open(interpretation_path, encoding="utf-8") as f:
            interpretation_report = json.load(f)

    literature_text = None
    if literature_path:
        with open(literature_path, encoding="utf-8") as f:
            literature_text = f.read()

    return {
        "topic": topic,
        "execution_report": execution_report,
        "execution_path": execution_path,
        "interpretation_report": interpretation_report,
        "interpretation_path": interpretation_path,
        "literature_text": literature_text,
        "literature_path": literature_path,
    }


# ---------------------------------------------------------
# Gedeelde retry-wrapper voor de 3 hoofdstuk-generatoren
# ---------------------------------------------------------

def _generate_chapter_text(system_prompt: str, user_prompt: str, model: str = MODEL,
                            max_retries: int = 2, max_tokens: int = 2000) -> str:
    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                max_tokens=max_tokens,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
            )
            text = response.choices[0].message.content.strip()
            if not text:
                raise ValueError("Leeg antwoord ontvangen")
            return text
        except Exception as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"    Poging {attempt + 1} mislukt ({e}), probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                raise RuntimeError(f"Kon hoofdstuk niet genereren na {max_retries + 1} pogingen: {e}")


# ---------------------------------------------------------
# STAP 0: INTRODUCTION
# ---------------------------------------------------------
# Komt VOOR de andere hoofdstukken. Geschreven na Method/Results/Discussion in de
# code (die geven context: onderzoeksvraag, hypothese, literatuur), maar leest als
# het EERSTE hoofdstuk van het document.

INTRODUCTION_SYSTEM_PROMPT = """Je schrijft, in het Engels, een formeel INTRODUCTION-
hoofdstuk — het EERSTE hoofdstuk van een kort, autonoom gegenereerd onderzoeksdocument
over één specifiek CS-onderwerp (in de stijl van een masterproef-hoofdstuk). De lezer
heeft op dit punt nog niets anders gelezen: dit hoofdstuk moet op zichzelf kunnen staan
als introductie tot alles wat volgt.

Je krijgt: het onderwerp, de hypothese, de onderzoeksvraag, de rationale voor het
gekozen experiment-type, en (indien beschikbaar) de literatuurstudie-tekst.

Het hoofdstuk moet behandelen:
1. Kadering van het onderwerp: waarom is dit een relevant onderzoeksgebied? Gebruik de
   gegeven literatuurstudie als basis indien aanwezig; is die er niet, kader dan op
   basis van wat er in de rationale/onderzoeksvraag zelf al aan context zit, zonder
   zelf nieuwe feiten over het vakgebied te verzinnen.
2. ÉÉN tot twee zinnen (niet meer) die vermelden dat dit volledige onderzoek — van
   hypothese tot experiment tot interpretatie — autonoom werd uitgevoerd door een
   AI-onderzoekssysteem, zonder menselijke tussenkomst tijdens de uitvoering. De
   volledige uitleg daarover staat in het Method-hoofdstuk — herhaal die hier niet.
3. De onderzoeksvraag EN de hypothese expliciet en letterlijk vermelden.
4. Een korte schets van de opbouw van de rest van het document (literatuurstudie,
   methode, resultaten, discussie, conclusie) — generiek geformuleerd (bv. "the
   remainder of this document proceeds as follows"), zonder specifieke
   hoofdstuknummers te verzinnen.

DIEPGANG EN LENGTE:
- Streefomvang: ongeveer 300-450 woorden.

BELANGRIJKE REGELS:
- Baseer je UITSLUITEND op de gegeven informatie. Verzin GEEN feiten over het
  vakgebied die niet in de gegeven literatuurstudie of rationale staan.
- Schrijf in formeel, academisch Engels.
- Output in Markdown, met als titel "# Introduction"."""


def write_introduction_chapter(materials: dict, model: str = MODEL) -> str:
    execution_report = materials["execution_report"]
    if not execution_report:
        raise ValueError(
            f"Geen uitvoeringsverslag gevonden voor '{materials['topic']}' — "
            f"kan geen Introduction-hoofdstuk schrijven. Draai eerst execution/execute_experiment.py."
        )

    spec = execution_report["spec"]
    literature_text = materials["literature_text"]

    user_prompt = f"""Topic: {materials['topic']}

Hypothese: {spec.get('hypothesis', '(geen hypothese vooraf geformuleerd — ouder ontwerp)')}
Onderzoeksvraag: {spec['research_question']}
Rationale voor het gekozen experiment-type: {spec['rationale']}

LITERATUURSTUDIE (voor context/kadering):
{literature_text if literature_text else '(GEEN literatuurstudie beschikbaar voor dit onderwerp.)'}

Schrijf het Introduction-hoofdstuk volgens de instructies uit de systeemprompt."""

    print("  Introduction-hoofdstuk schrijven...")
    return _generate_chapter_text(INTRODUCTION_SYSTEM_PROMPT, user_prompt, model=model)


# ---------------------------------------------------------
# STAP 1: METHOD
# ---------------------------------------------------------

METHOD_SYSTEM_PROMPT = """Je schrijft, in het Engels, een formeel METHOD-hoofdstuk voor
een masterproef. Het experiment dat je beschrijft werd autonoom, zonder menselijke
tussenkomst, ONTWORPEN en UITGEVOERD door een AI-onderzoekssysteem — dat is zelf een
kernonderdeel van deze thesis, dus dit hoort expliciet en kort vermeld te worden, niet
verstopt of weggelaten.

Je krijgt: de experiment-specificatie (type experiment, onderzoeksvraag, rationale,
geplande stappen, initieel ingeschatte tools/libraries), informatie over een eventueel
gebruikte externe databron, en de effectief uitgevoerde code van de geslaagde poging.

Het hoofdstuk moet behandelen:
0. De hypothese: de concrete, toetsbare hypothese die het AI-systeem zelf
   formuleerde (in een aparte stap, VOOR de methodologie ontworpen werd) — en,
   indien vermeld, of/hoe die expliciet gebaseerd was op een bevinding uit de
   literatuurstudie.
1. Het onderzoeksdesign: welk type experiment (bv. comparative benchmarking,
   simulation), en waarom dat past bij de onderzoeksvraag EN de hypothese.
2. De data: of een externe dataset nodig werd geacht is een BEWUSTE methodologische
   keuze (zie de gegeven "dataset_justification") — vermeld die onderbouwing expliciet.
   Vermeld daarna de exacte, gegeven bron/naam als een externe dataset effectief
   gebruikt werd. Als GEEN externe dataset gebruikt werd (ofwel omdat de methodologie
   dat niet nodig achtte, ofwel omdat er ondanks een geverifieerde bron toch op
   synthetische data teruggevallen moest worden tijdens de uitvoering — dit zijn TWEE
   verschillende situaties, verwar ze niet), vermeld dat expliciet en waarom.
3. De experimentele opzet: welke methode/aanpak werd effectief geïmplementeerd (op
   basis van de gegeven code), en hoe de evaluatie gebeurde (welke metrieken).
4. Eén paragraaf over de autonome uitvoering zelf: dat de code door een taalmodel
   gegenereerd en in een gesandboxte omgeving uitgevoerd werd, met automatisch
   foutherstel indien van toepassing (vermeld het aantal benodigde pogingen als dat
   gegeven is).

DIEPGANG EN LENGTE — DIT IS BELANGRIJK:
- Dit is een van de 3 hoofdstukken van een masterproef en moet daar qua omvang naar
  staan. Herleid een punt NIET tot 1-2 oppervlakkige zinnen: werk elk van de 4
  bovenstaande onderdelen uit tot een volwaardige paragraaf (meerdere zinnen), met
  concrete details uit de gegeven specificatie/code — geen vage samenvattingen
  ("a method was used to detect X") als een specifiekere beschrijving ("we used
  scikit-learn's Naive Bayes classifier fitted on ...") mogelijk is op basis van wat
  je gekregen hebt.
- Streefomvang: ongeveer 600-900 woorden voor het volledige hoofdstuk. Is er
  onvoldoende gegeven informatie om dat te halen zonder te verzinnen, ga dan zo diep
  mogelijk op wat er wél is in plaats van kunstmatig op te vullen.

BELANGRIJKE REGELS:
- Baseer je UITSLUITEND op de gegeven informatie. Verzin GEEN details, tools, of
  datasets die niet gegeven zijn.
- Schrijf in formeel, academisch Engels, geschikt voor een masterproef.
- Output in Markdown, met als titel "# Method" en subkopjes waar nuttig."""


def write_method_chapter(materials: dict, model: str = MODEL) -> str:
    execution_report = materials["execution_report"]
    if not execution_report:
        raise ValueError(
            f"Geen uitvoeringsverslag gevonden voor '{materials['topic']}' — "
            f"kan geen Method-hoofdstuk schrijven. Draai eerst execution/execute_experiment.py."
        )

    spec = execution_report["spec"]
    data_resource = execution_report.get("data_resource")
    successful_attempt = next((a for a in execution_report["attempts_log"] if a["success"]), None)

    user_prompt = f"""Topic: {materials['topic']}

EXPERIMENT-SPECIFICATIE:
Hypothese: {spec.get('hypothesis', '(geen hypothese vooraf geformuleerd — ouder ontwerp, van vóór deze stap bestond)')}
Type experiment: {spec['experiment_type']}
Onderzoeksvraag: {spec['research_question']}
Rationale: {spec['rationale']}
Externe dataset nodig geacht (methodologische keuze): {spec.get('requires_external_dataset', '(onbekend, ouder ontwerp)')}
Onderbouwing van die dataset-keuze: {spec.get('dataset_justification', '(niet gegeven, ouder ontwerp)')}
Geplande stappen: {spec['steps']}
Initieel ingeschatte tools/libraries: {spec['required_tools_or_libraries']}

DATA-RESOURCE:
{json.dumps(data_resource, ensure_ascii=False, indent=2) if data_resource else 'Geen externe dataset gebruikt (synthetische/gesimuleerde data).'}

UITVOERING:
Aantal pogingen nodig: {execution_report['attempts_made']}/{execution_report['max_attempts']}
Effectief uitgevoerde code (laatste, geslaagde poging):
{successful_attempt['code'] if successful_attempt else '(geen geslaagde poging beschikbaar)'}

Schrijf het Method-hoofdstuk volgens de instructies uit de systeemprompt."""

    print("  Method-hoofdstuk schrijven...")
    return _generate_chapter_text(METHOD_SYSTEM_PROMPT, user_prompt, model=model)


# ---------------------------------------------------------
# STAP 2: RESULTS
# ---------------------------------------------------------

RESULTS_SYSTEM_PROMPT = """Je schrijft, in het Engels, een formeel RESULTS-hoofdstuk
voor een masterproef. Dit hoofdstuk RAPPORTEERT enkel de bevindingen — GEEN
interpretatie, GEEN bespreking van betekenis of beperkingen (dat komt in een apart
Discussion-hoofdstuk). Een Results-hoofdstuk presenteert de concrete cijfers/
bevindingen zo objectief en feitelijk mogelijk.

Je krijgt: het antwoord op de onderzoeksvraag, de kernbevindingen, en de ruwe
output-data van het experiment.

DIEPGANG EN LENGTE — DIT IS BELANGRIJK:
- Dit is een van de 3 hoofdstukken van een masterproef en moet daar qua omvang naar
  staan — ook al is het feitelijk van aard, "feitelijk" betekent niet "kort". Werk
  ELK gegeven resultaat/metriek/vergelijking apart uit i.p.v. alles in 1-2 algemene
  zinnen samen te vatten. Beschrijf bv. per vergeleken model/conditie een eigen
  (korte) paragraaf met zijn concrete cijfers, en benoem expliciet feitelijke
  vergelijkingen tussen de resultaten (bv. "Model 0 scored X points higher on F1
  than Model 2") — dat is nog steeds rapporteren, geen interpretatie.
- Gebruik gerust een tabel of lijst in Markdown als dat de cijfers overzichtelijker
  maakt, aanvullend op de doorlopende tekst — bij meerdere condities/schaalgroottes
  is een tabel met één rij per conditie vaak duidelijker dan doorlopend proza.
- Als de data een spreiding bevat (standaardafwijking, min/max, meerdere trials),
  rapporteer die dan expliciet naast het gemiddelde — "12.9 ± 1.3" zegt meer dan
  enkel "12.9".
- Streefomvang: ongeveer 400-700 woorden, afhankelijk van hoeveel resultaten er
  gegeven zijn. Verzin geen extra resultaten om aan een lengte te komen.

BELANGRIJKE REGELS:
- Gebruik de CONCRETE cijfers uit de gegeven data — geen vage bewoordingen zoals
  "performed well", wel de exacte waarden.
- Verzin GEEN cijfers of bevindingen die niet expliciet gegeven zijn.
- Vermijd interpretatieve taal ("this shows that...", "this suggests...") — dat
  hoort in het Discussion-hoofdstuk, niet hier.
- Schrijf in formeel, academisch Engels.
- Output in Markdown, met als titel "# Results"."""


def write_results_chapter(materials: dict, model: str = MODEL) -> str:
    interpretation_report = materials["interpretation_report"]
    execution_report = materials["execution_report"]
    if not interpretation_report:
        raise ValueError(
            f"Geen interpretatieverslag gevonden voor '{materials['topic']}' — "
            f"kan geen Results-hoofdstuk schrijven. Draai eerst interpretation/interpret_results.py."
        )

    interp = interpretation_report["interpretation"]
    final_output = execution_report.get("final_output") if execution_report else None
    research_question = execution_report["spec"]["research_question"] if execution_report else "(onbekend)"

    user_prompt = f"""Topic: {materials['topic']}

Onderzoeksvraag: {research_question}
Experiment geslaagd: {interp['experiment_succeeded']}
Antwoord op de onderzoeksvraag: {interp['answer_to_research_question']}
Kernbevindingen: {interp['key_findings']}
Ruwe output-data (output.json van het experiment):
{json.dumps(final_output, ensure_ascii=False, indent=2) if final_output else '(niet beschikbaar)'}

Schrijf het Results-hoofdstuk volgens de instructies uit de systeemprompt."""

    print("  Results-hoofdstuk schrijven...")
    return _generate_chapter_text(RESULTS_SYSTEM_PROMPT, user_prompt, model=model)


# ---------------------------------------------------------
# STAP 3: DISCUSSION
# ---------------------------------------------------------

DISCUSSION_SYSTEM_PROMPT = """Je schrijft, in het Engels, een formeel DISCUSSION-
hoofdstuk voor een masterproef.

Het hoofdstuk moet:
1. De resultaten interpreteren in het licht van de onderzoeksvraag EN expliciet
   het lot van de oorspronkelijke hypothese bespreken (bevestigd, verworpen,
   gedeeltelijk, of niet conclusief) — vermeld dit expliciet, verstop het niet.
2. De resultaten VERBINDEN met de bevindingen uit de meegegeven literatuurstudie —
   komen de resultaten overeen met wat de literatuur suggereert, of wijken ze af, en
   waarom zou dat kunnen zijn? Als er GEEN literatuurstudie beschikbaar is, vermeld
   dit expliciet i.p.v. te doen alsof er literatuurcontext meegewogen werd.
3. De beperkingen van het experiment eerlijk bespreken, gebaseerd op de gegeven
   trouw-aan-specificatie/beperkingen/voorbehoud-informatie — inclusief, waar
   relevant, dat dit experiment autonoom werd uitgevoerd binnen een beperkte
   omgeving (sandbox met beperkte dataset-/library-toegang).
4. Concrete aanbevelingen voor vervolgonderzoek formuleren.

DIEPGANG EN LENGTE — DIT IS BELANGRIJK:
- Dit is een van de 3 hoofdstukken van een masterproef en moet daar qua omvang naar
  staan. Werk elk van de 4 bovenstaande onderdelen uit tot een eigen paragraaf
  (meerdere zinnen, niet 1 samenvattende zin) — vooral onderdeel 2 (verbinding met de
  literatuur) verdient meerdere concrete, specifiek benoemde vergelijkingen met
  individuele bevindingen/auteurs uit de literatuurstudie, niet één vage algemene
  verwijzing naar "de literatuur".
- Streefomvang: ongeveer 800-1200 woorden voor het volledige hoofdstuk. Is er
  onvoldoende gegeven informatie (bv. geen literatuurstudie beschikbaar) om dat te
  halen zonder te verzinnen, ga dan zo diep mogelijk op wat er wél is.

BELANGRIJKE REGELS:
- Baseer je UITSLUITEND op de gegeven informatie (interpretatie-resultaat +
  literatuurstudie-tekst indien aanwezig). Verzin GEEN claims over de literatuur die
  niet letterlijk of duidelijk afgeleid uit de gegeven tekst staan.
- Wees eerlijk over beperkingen — dit is een vroege-fase prototypesysteem, geen
  volwaardig gevalideerd onderzoeksinstrument, en dat mag/moet uit de toon blijken
  zonder het experiment onnodig af te breken.
- Schrijf in formeel, academisch Engels.
- Output in Markdown, met als titel "# Discussion"."""


def write_discussion_chapter(materials: dict, model: str = MODEL) -> str:
    interpretation_report = materials["interpretation_report"]
    if not interpretation_report:
        raise ValueError(
            f"Geen interpretatieverslag gevonden voor '{materials['topic']}' — "
            f"kan geen Discussion-hoofdstuk schrijven. Draai eerst interpretation/interpret_results.py."
        )

    interp = interpretation_report["interpretation"]
    literature_text = materials["literature_text"]

    user_prompt = f"""Topic: {materials['topic']}

RESULTAAT-INTERPRETATIE:
Antwoord op de onderzoeksvraag: {interp['answer_to_research_question']}
Hypothese-oordeel: {interp.get('hypothesis_verdict', {'verdict': 'n.v.t.', 'explanation': 'geen hypothese vooraf geformuleerd'})}
Kernbevindingen: {interp['key_findings']}
Trouw aan specificatie: {interp['fidelity_to_specification']}
Beperkingen: {interp['limitations']}
Vertrouwen/voorbehoud: {interp['confidence_caveat']}
Voorgestelde vervolgstappen: {interp['suggested_next_steps']}

LITERATUURSTUDIE (voor context/vergelijking):
{literature_text if literature_text else '(GEEN literatuurstudie beschikbaar voor dit onderwerp.)'}

Schrijf het Discussion-hoofdstuk volgens de instructies uit de systeemprompt."""

    print("  Discussion-hoofdstuk schrijven...")
    return _generate_chapter_text(DISCUSSION_SYSTEM_PROMPT, user_prompt, model=model, max_tokens=2500)


# ---------------------------------------------------------
# STAP 4: CONCLUSION
# ---------------------------------------------------------
# Sluit het document af, NA Discussion. Bewust een SYNTHESE, geen nieuwe inhoud —
# vergelijkbaar met hoe Results geen interpretatie mag bevatten (dat hoort in
# Discussion), mag Conclusion geen NIEUWE claims/argumenten introduceren die niet
# al ergens anders in het document staan.

CONCLUSION_SYSTEM_PROMPT = """Je schrijft, in het Engels, een formeel CONCLUSION-
hoofdstuk — het LAATSTE hoofdstuk van een kort, autonoom gegenereerd
onderzoeksdocument, dat na Introduction, Method, Results en Discussion komt.

Je krijgt: de onderzoeksvraag, de hypothese, het hypothese-oordeel, de kernbevindingen,
de beperkingen, en de voorgestelde vervolgstappen uit de interpretatie.

Het hoofdstuk moet behandelen:
1. Een BEKNOPTE herhaling van de onderzoeksvraag/hypothese en een synthese van het
   antwoord/hypothese-oordeel — dit werd al in detail besproken in Discussion, hier
   enkel kort samenvatten, niet opnieuw uitleggen.
2. De belangrijkste bijdrage/het belangrijkste inzicht van dit onderzoek, in 1-2
   zinnen.
3. Een korte herhaling van de belangrijkste beperking(en) — kort, niet volledig
   heruitgewerkt.
4. Concrete aanbevelingen voor vervolgonderzoek, gebaseerd op de gegeven
   vervolgstappen — mag bondiger en meer afsluitend geformuleerd zijn dan in
   Discussion, maar introduceer geen vervolgstap die daar nog niet genoemd werd.

DIEPGANG EN LENGTE:
- Streefomvang: ongeveer 200-350 woorden. Dit is een synthese/afsluiting, geen
  plek om nieuwe diepgang toe te voegen — bondig is hier net gepast.

BELANGRIJKE REGELS:
- Introduceer GEEN nieuwe claims, cijfers, of argumenten die niet al elders in het
  document (impliciet via de gegeven interpretatie) aan bod kwamen. Dit hoofdstuk
  vat samen en sluit af, het onderzoekt niet opnieuw.
- Schrijf in formeel, academisch Engels.
- Output in Markdown, met als titel "# Conclusion"."""


def write_conclusion_chapter(materials: dict, model: str = MODEL) -> str:
    execution_report = materials["execution_report"]
    interpretation_report = materials["interpretation_report"]
    if not execution_report or not interpretation_report:
        raise ValueError(
            f"Geen volledig uitvoerings-/interpretatieverslag gevonden voor "
            f"'{materials['topic']}' — kan geen Conclusion-hoofdstuk schrijven."
        )

    spec = execution_report["spec"]
    interp = interpretation_report["interpretation"]

    user_prompt = f"""Topic: {materials['topic']}

Onderzoeksvraag: {spec['research_question']}
Hypothese: {spec.get('hypothesis', '(geen hypothese vooraf geformuleerd — ouder ontwerp)')}
Hypothese-oordeel: {interp.get('hypothesis_verdict', {'verdict': 'n.v.t.', 'explanation': 'geen hypothese vooraf geformuleerd'})}
Kernbevindingen: {interp['key_findings']}
Beperkingen: {interp['limitations']}
Voorgestelde vervolgstappen: {interp['suggested_next_steps']}

Schrijf het Conclusion-hoofdstuk volgens de instructies uit de systeemprompt."""

    print("  Conclusion-hoofdstuk schrijven...")
    return _generate_chapter_text(CONCLUSION_SYSTEM_PROMPT, user_prompt, model=model)


# ---------------------------------------------------------
# STAP 4: Alles samen + opslaan
# ---------------------------------------------------------

def write_thesis_chapters(topic: str, model: str = MODEL) -> dict:
    start_time = time.time()  # zie research_design/design_experiment.py: tijd als evaluatiemetriek
    print(f"Bronmateriaal inladen voor onderwerp: {topic}")
    materials = load_source_materials(topic)

    print(f"  Uitvoeringsverslag: {'gevonden' if materials['execution_report'] else 'NIET gevonden'}")
    print(f"  Interpretatieverslag: {'gevonden' if materials['interpretation_report'] else 'NIET gevonden'}")
    print(f"  Literatuurstudie: {'gevonden' if materials['literature_text'] else 'NIET gevonden'}")
    print()

    introduction = write_introduction_chapter(materials, model=model)
    method = write_method_chapter(materials, model=model)
    results = write_results_chapter(materials, model=model)
    discussion = write_discussion_chapter(materials, model=model)
    conclusion = write_conclusion_chapter(materials, model=model)

    print(f"\nSchrijffase duurde {round(time.time() - start_time, 2)}s voor alle 5 hoofdstukken.")

    # Voor de appendices/figuur (zie save_thesis_chapters): letterlijk hergebruikt
    # materiaal uit het uitvoeringsverslag, NIET opnieuw door een LLM laten
    # genereren -- de effectief uitgevoerde code en de ruwe resultaten zijn al
    # feitelijk en volledig, een LLM-stap zou hier enkel risico op parafrase/
    # verzinning toevoegen zonder toegevoegde waarde.
    execution_report = materials["execution_report"]
    successful_attempt = None
    if execution_report:
        successful_attempt = next(
            (a for a in execution_report["attempts_log"] if a["success"]), None
        )

    return {
        "topic": topic,
        "introduction": introduction,
        # Letterlijk het al bestaande literatuurstudie-hoofdstuk (data/chapters/) --
        # NIET opnieuw laten schrijven. None als er geen literatuurstudie gevonden
        # werd voor dit onderwerp (zie load_source_materials()).
        "literature_review": materials["literature_text"],
        "method": method,
        "results": results,
        "discussion": discussion,
        "conclusion": conclusion,
        "plot_path": execution_report.get("plot_path") if execution_report else None,
        "appendix_code": successful_attempt["code"] if successful_attempt else None,
        "appendix_data": execution_report.get("final_output") if execution_report else None,
        "sources": {
            "execution_report": materials["execution_path"],
            "interpretation_report": materials["interpretation_path"],
            "literature_chapter": materials["literature_path"],
        },
        "generated_at": datetime.now().isoformat(),
        "duration_seconds": round(time.time() - start_time, 2),
    }


def _copy_plot_next_to_output(plot_path: str | None, folder: str, safe_topic: str, timestamp: str) -> str | None:
    """Kopieert de door de sandbox-code gegenereerde plot (zie execute_experiment.py,
    find_plot_file()) naast het thesisdocument, zodat het .md-bestand zelfstandig
    verplaatsbaar/deelbaar is i.p.v. te verwijzen naar een pad diep in sandbox/runs/.
    Geeft de BESTANDSNAAM (niet het volledige pad) terug, geschikt voor een relatieve
    Markdown-afbeeldingsverwijzing -- of None als er geen plot was."""
    if not plot_path or not os.path.isfile(plot_path):
        return None
    plot_filename = f"{safe_topic}_{timestamp}_plot.png"
    shutil.copyfile(plot_path, os.path.join(folder, plot_filename))
    return plot_filename


def _build_appendices(chapters: dict, plot_filename: str | None) -> str:
    """Bouwt de appendices met LETTERLIJK, ongewijzigd hergebruikt materiaal (de
    effectief uitgevoerde code + de ruwe resultaten) -- puur Python-samenstelling,
    geen LLM-stap, dus geen risico op parafrase of verzinning van wat hier staat."""
    parts = []

    if chapters.get("appendix_code"):
        parts.append(
            "# Appendix A: Experiment Code\n\n"
            "The following code was autonomously generated and executed (in an "
            "isolated sandbox) to run this experiment.\n\n"
            f"```python\n{chapters['appendix_code']}\n```"
        )

    if chapters.get("appendix_data") is not None:
        parts.append(
            "# Appendix B: Raw Results Data\n\n"
            "The raw contents of `output.json` as written by the experiment code above.\n\n"
            f"```json\n{json.dumps(chapters['appendix_data'], indent=2, ensure_ascii=False)}\n```"
        )

    return "\n\n".join(parts)


def save_thesis_chapters(chapters: dict, folder: str = "thesis_writing/output") -> tuple[str, str]:
    os.makedirs(folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = _safe_topic(chapters["topic"])

    md_filename = f"{folder}/{safe_topic}_{timestamp}.md"
    # Literatuurstudie komt tussen Introduction en Method -- letterlijk overgenomen,
    # niet herschreven. Ontbreekt ze (geen literatuurstudie gedraaid voor dit
    # onderwerp), dan wordt dat expliciet vermeld i.p.v. gewoon overgeslagen.
    literature_section = chapters.get("literature_review") or (
        "# Literature Review\n\n*(No literature review was available for this topic "
        "at the time these chapters were generated.)*"
    )

    # Figuur: NA Results ingevoegd (niet door het model zelf geschreven -- het kent
    # het bestandspad niet -- maar hier programmatisch toegevoegd als het bestaat).
    plot_filename = _copy_plot_next_to_output(chapters.get("plot_path"), folder, safe_topic, timestamp)
    results_section = chapters["results"]
    if plot_filename:
        results_section += (
            f"\n\n![Autonomously generated visualization of the experiment results]"
            f"({plot_filename})\n\n*Figure 1: visualization generated by the "
            f"experiment code itself (see Appendix A) as part of its output.*"
        )

    appendices = _build_appendices(chapters, plot_filename)

    sections = [
        chapters["introduction"], literature_section, chapters["method"],
        results_section, chapters["discussion"], chapters["conclusion"],
    ]
    if appendices:
        sections.append(appendices)
    full_text = "\n\n".join(sections) + "\n"

    with open(md_filename, "w", encoding="utf-8") as f:
        f.write(full_text)

    json_filename = f"{folder}/{safe_topic}_{timestamp}.json"
    with open(json_filename, "w", encoding="utf-8") as f:
        json.dump(chapters, f, indent=2, ensure_ascii=False)

    print(f"\nThesishoofdstukken (leesbaar) opgeslagen in: {md_filename}")
    print(f"Volledige data + bronvermelding opgeslagen in: {json_filename}")
    return md_filename, json_filename


# ---------------------------------------------------------
# Test
# ---------------------------------------------------------

if __name__ == "__main__":
    topic = "hallucination detection in large language models"

    chapters = write_thesis_chapters(topic)

    print("\n" + "=" * 80)
    print(chapters["introduction"])
    print("\n" + "=" * 80)
    print(chapters["literature_review"] or "(geen literatuurstudie beschikbaar)")
    print("\n" + "=" * 80)
    print(chapters["method"])
    print("\n" + "=" * 80)
    print(chapters["results"])
    print("\n" + "=" * 80)
    print(chapters["discussion"])
    print("\n" + "=" * 80)
    print(chapters["conclusion"])

    save_thesis_chapters(chapters)
