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
# ONDERZOEKSPROGRAMMA (sinds 8 september 2026): dit hoofdstuk-schrijfmodule
# behandelt niet langer 1 experiment, maar N SAMENHANGENDE deelexperimenten
# (zie research_design/formulate_research_programme.py). De belangrijkste
# ontwerpeis, letterlijk van de student: "zorg dat een overzicht bewaard
# blijft... en dat het niet zo loshangende stukken worden". Concreet betekent
# dat hier:
# - Introduction kadert de OVERKOEPELENDE vraag en hoe de deelhypotheses
#   daarbinnen passen (niet N losse hypotheses).
# - Method/Results krijgen een gedeelde inleidende alinea + per-experiment
#   subsecties (wél apart genoeg voor detail, MET een gemeenschappelijk kader).
# - Discussion is de kern van de samenhang: ÉÉN doorlopende synthese die de
#   deelexperimenten expliciet met elkaar verbindt, GEEN N na elkaar geplakte
#   mini-discussies (zie de expliciete instructie in DISCUSSION_SYSTEM_PROMPT).
# - Conclusion sluit het hele programma af, niet elk experiment apart.
#
# Achterwaarts compatibel: write_thesis_chapters(topic) zonder experiments/
# programme valt terug op de oude, enkelvoudige bestand-discovery
# (load_source_materials) en verpakt dat als een "programma van 1" -- dezelfde
# schrijffuncties werken dus voor zowel 1 als N experimenten.


def _safe_topic(topic: str) -> str:
    return topic.replace(" ", "_").replace("/", "_")


def find_latest_file(folder: str, topic: str, extension: str) -> str | None:
    safe_topic = _safe_topic(topic)
    files = glob.glob(os.path.join(folder, f"{safe_topic}_*{extension}"))
    if not files:
        return None
    return max(files, key=os.path.getmtime)


def load_source_materials(topic: str) -> dict:
    """
    Achterwaartse-compatibiliteitspad: laadt het NIEUWSTE uitvoerings-/
    interpretatieverslag voor dit onderwerp (zoals vóór het onderzoeksprogramma
    bestond) en verpakt dat als één experiment in een "programma van 1", zodat
    write_thesis_chapters() dezelfde code kan gebruiken ongeacht of het via
    run_pipeline.py (met een echt programma) of los (dit pad) aangeroepen wordt.
    """
    execution_path = find_latest_file("execution/output", topic, ".json")
    interpretation_path = find_latest_file("interpretation/output", topic, ".json")
    literature_path = find_latest_file("data/chapters", topic, ".md")

    execution_report = None
    if execution_path:
        with open(execution_path, encoding="utf-8") as f:
            execution_report = json.load(f)

    interp = None
    if interpretation_path:
        with open(interpretation_path, encoding="utf-8") as f:
            interp = json.load(f)["interpretation"]

    literature_text = None
    if literature_path:
        with open(literature_path, encoding="utf-8") as f:
            literature_text = f.read()

    experiments = []
    if execution_report and interp:
        experiments = [{
            "index": 1,
            "hypothesis_entry": None,
            "spec": execution_report["spec"],
            "exec_report": execution_report,
            "interp": interp,
            "execution_path": execution_path,
            "interpretation_path": interpretation_path,
        }]

    return {
        "topic": topic,
        "literature_text": literature_text,
        "literature_path": literature_path,
        "programme": None,
        "experiments": experiments,
    }


# ---------------------------------------------------------
# Gedeelde retry-wrapper voor de hoofdstuk-generatoren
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
# Gedeelde helper: één experiment naar een leesbaar tekstblok voor de prompts
# ---------------------------------------------------------

def _experiment_context_block(exp: dict, total: int) -> str:
    spec = exp["spec"]
    exec_report = exp["exec_report"]
    interp = exp["interp"]
    data_resource = exec_report.get("data_resource")
    successful_attempt = next((a for a in exec_report["attempts_log"] if a["success"]), None)
    relation = (exp.get("hypothesis_entry") or {}).get("relation_to_other_hypotheses")

    # hypothesis_verdict/fidelity_to_specification zijn zelf dicts ({"verdict"/
    # "assessment": ..., "explanation": ...}, zie interpretation/interpret_
    # results.py) -- expliciet uitpakken i.p.v. de rauwe dict-repr in de prompt
    # te laten belanden.
    verdict = interp["hypothesis_verdict"]
    fidelity = interp["fidelity_to_specification"]

    return f"""=== EXPERIMENT {exp['index']}{f'/{total}' if total > 1 else ''} ===
Hypothese: {spec.get('hypothesis', '(onbekend)')}
{"Verband met de andere deelexperimenten: " + relation if relation else ""}
Type experiment: {spec['experiment_type']}
Onderzoeksvraag: {spec['research_question']}
Rationale: {spec['rationale']}
Externe dataset nodig geacht (methodologische keuze): {spec.get('requires_external_dataset', '(onbekend)')}
Onderbouwing van die dataset-keuze: {spec.get('dataset_justification', '(niet gegeven)')}
Geplande stappen: {spec['steps']}
DATA-RESOURCE: {json.dumps(data_resource, ensure_ascii=False) if data_resource else 'Geen externe dataset gebruikt (synthetische/gesimuleerde data).'}
Aantal uitvoeringspogingen nodig: {exec_report['attempts_made']}/{exec_report['max_attempts']}
Effectief uitgevoerde code (laatste, geslaagde poging):
{successful_attempt['code'] if successful_attempt else '(geen geslaagde poging beschikbaar)'}

Experiment geslaagd: {interp['experiment_succeeded']}
Antwoord op de onderzoeksvraag: {interp['answer_to_research_question']}
Hypothese-oordeel: {verdict['verdict']} — {verdict['explanation']}
Kernbevindingen: {interp['key_findings']}
Trouw aan specificatie: {fidelity['assessment']} — {fidelity['explanation']}
Beperkingen: {interp['limitations']}
Vertrouwen/voorbehoud: {interp['confidence_caveat']}
Voorgestelde vervolgstappen: {interp['suggested_next_steps']}
Ruwe output-data: {json.dumps(exec_report.get('final_output'), ensure_ascii=False) if exec_report.get('final_output') else '(niet beschikbaar)'}
"""


def _programme_header(materials: dict) -> str:
    programme = materials.get("programme")
    n = len(materials["experiments"])
    if not programme:
        return f"Dit onderzoek bestaat uit {n} experiment (geen apart onderzoeksprogramma, ouder/enkelvoudig ontwerp)."
    return f"""Overkoepelende onderzoeksvraag: {programme['overarching_question']}
Programma-rationale (waarom deze {n} deelhypotheses samen een zinvol geheel vormen): {programme['programme_rationale']}"""


# ---------------------------------------------------------
# STAP 0: INTRODUCTION
# ---------------------------------------------------------

INTRODUCTION_SYSTEM_PROMPT = """Je schrijft, in het Engels, een formeel INTRODUCTION-
hoofdstuk — het EERSTE hoofdstuk van een kort, autonoom gegenereerd onderzoeksdocument
over één specifiek CS-onderwerp (in de stijl van een masterproef-hoofdstuk). De lezer
heeft op dit punt nog niets anders gelezen: dit hoofdstuk moet op zichzelf kunnen staan
als introductie tot alles wat volgt.

Je krijgt: het onderwerp, de overkoepelende onderzoeksvraag, de programma-rationale
(waarom de deelhypotheses samen een zinvol geheel vormen), elke deelhypothese apart,
en (indien beschikbaar) de literatuurstudie-tekst.

Het hoofdstuk moet behandelen:
1. Kadering van het onderwerp: waarom is dit een relevant onderzoeksgebied? Gebruik de
   gegeven literatuurstudie als basis indien aanwezig; is die er niet, kader dan op
   basis van wat er in de rationale/onderzoeksvraag zelf al aan context zit, zonder
   zelf nieuwe feiten over het vakgebied te verzinnen.
2. ÉÉN tot twee zinnen (niet meer) die vermelden dat dit volledige onderzoek — van
   hypothese(s) tot experiment(en) tot interpretatie — autonoom werd uitgevoerd door
   een AI-onderzoekssysteem, zonder menselijke tussenkomst tijdens de uitvoering. De
   volledige uitleg daarover staat in het Method-hoofdstuk — herhaal die hier niet.
3. De OVERKOEPELENDE onderzoeksvraag expliciet vermelden. Zijn er MEERDERE
   deelhypotheses: som ze kort op EN leg — op basis van de gegeven programma-
   rationale — uit hoe ze SAMEN die overkoepelende vraag aanpakken (bv. "dit wordt
   onderzocht via drie complementaire experimenten die respectievelijk X, Y, en Z
   testen"). Dit moet lezen als één samenhangend onderzoek, geen opsomming van
   losse, ongerelateerde items. Is er maar ÉÉN hypothese, vermeld die dan gewoon
   direct.
4. Een korte schets van de opbouw van de rest van het document — generiek
   geformuleerd, zonder specifieke hoofdstuknummers te verzinnen.

DIEPGANG EN LENGTE:
- Streefomvang: ongeveer 350-550 woorden (meer bij meerdere deelhypotheses, om
  elk kort te kunnen kaderen).

BELANGRIJKE REGELS:
- Baseer je UITSLUITEND op de gegeven informatie. Verzin GEEN feiten over het
  vakgebied die niet in de gegeven literatuurstudie of rationale staan.
- Schrijf in formeel, academisch Engels.
- Output in Markdown, met als titel "# Introduction"."""


def write_introduction_chapter(materials: dict, model: str = MODEL) -> str:
    experiments = materials["experiments"]
    literature_text = materials["literature_text"]

    hypotheses_block = "\n\n".join(
        f"Deelhypothese {exp['index']}: {exp['spec'].get('hypothesis', '(onbekend)')}"
        + (f"\nVerband met de andere: {(exp.get('hypothesis_entry') or {}).get('relation_to_other_hypotheses', '')}"
           if exp.get("hypothesis_entry") else "")
        for exp in experiments
    )

    user_prompt = f"""Topic: {materials['topic']}

{_programme_header(materials)}

DEELHYPOTHESES:
{hypotheses_block}

LITERATUURSTUDIE (voor context/kadering):
{literature_text if literature_text else '(GEEN literatuurstudie beschikbaar voor dit onderwerp.)'}

Schrijf het Introduction-hoofdstuk volgens de instructies uit de systeemprompt."""

    print("  Introduction-hoofdstuk schrijven...")
    return _generate_chapter_text(INTRODUCTION_SYSTEM_PROMPT, user_prompt, model=model, max_tokens=1400)


# ---------------------------------------------------------
# STAP 1: METHOD
# ---------------------------------------------------------

METHOD_SYSTEM_PROMPT = """Je schrijft, in het Engels, een formeel METHOD-hoofdstuk voor
een masterproef. Het/de experiment(en) dat/die je beschrijft werden autonoom, zonder
menselijke tussenkomst, ONTWORPEN en UITGEVOERD door een AI-onderzoekssysteem — dat is
zelf een kernonderdeel van deze thesis, dus dit hoort expliciet en kort vermeld te
worden, niet verstopt of weggelaten.

Je krijgt de overkoepelende onderzoeksvraag/programma-rationale, en per experiment:
de specificatie (type, onderzoeksvraag, rationale, geplande stappen, dataset-
verantwoording) en de effectief uitgevoerde code.

STRUCTUUR — DIT IS BELANGRIJK:
1. Begin met EEN gedeelde inleidende alinea over het algemene onderzoeksdesign: als
   er meerdere experimenten zijn, leg uit (op basis van de programma-rationale) hoe
   ze SAMEN de overkoepelende vraag aanpakken — dit is het overzicht dat de lezer
   moet vasthouden doorheen de rest van het hoofdstuk.
2. Schrijf dan, ALS ER MEERDERE EXPERIMENTEN ZIJN, per experiment een EIGEN
   sub-sectie met een kort beschrijvend kopje (## Experiment N: <korte titel>). Is
   er maar één experiment, dan is er geen aparte sub-sectie nodig, schrijf gewoon
   doorlopend.
3. Elke (sub-)sectie behandelt: de hypothese, het onderzoeksdesign/experiment-type,
   de data (dataset-verantwoording + welke bron effectief gebruikt werd, of
   expliciet waarom niet), de experimentele opzet (wat de code effectief
   implementeerde), en het aantal benodigde uitvoeringspogingen.
4. Sluit af met ÉÉN gedeelde paragraaf over de autonome uitvoering als geheel
   (AI-gegenereerde code, sandbox, automatisch foutherstel) — dit hoeft niet
   herhaald te worden per experiment.

DIEPGANG EN LENGTE — DIT IS BELANGRIJK:
- Elke experiment-sectie verdient minstens 250-350 woorden eigen diepgang, met
  concrete details uit de gegeven specificatie/code — geen vage samenvattingen
  ("a method was used to detect X") als een specifiekere beschrijving mogelijk is.
- Totale streefomvang: ongeveer (500 + 300 × aantal experimenten) woorden. Is er
  onvoldoende gegeven informatie om dat te halen zonder te verzinnen, ga dan zo
  diep mogelijk op wat er wél is in plaats van kunstmatig op te vullen.

BELANGRIJKE REGELS:
- Baseer je UITSLUITEND op de gegeven informatie. Verzin GEEN details, tools, of
  datasets die niet gegeven zijn.
- Schrijf in formeel, academisch Engels, geschikt voor een masterproef.
- Output in Markdown, met als titel "# Method" en subkopjes waar nuttig."""


def write_method_chapter(materials: dict, model: str = MODEL) -> str:
    experiments = materials["experiments"]
    blocks = "\n\n".join(_experiment_context_block(exp, len(experiments)) for exp in experiments)

    user_prompt = f"""Topic: {materials['topic']}

{_programme_header(materials)}

{blocks}

Schrijf het Method-hoofdstuk volgens de instructies uit de systeemprompt."""

    print("  Method-hoofdstuk schrijven...")
    max_tokens = 1400 + 700 * len(experiments)
    return _generate_chapter_text(METHOD_SYSTEM_PROMPT, user_prompt, model=model, max_tokens=max_tokens)


# ---------------------------------------------------------
# STAP 2: RESULTS
# ---------------------------------------------------------

RESULTS_SYSTEM_PROMPT = """Je schrijft, in het Engels, een formeel RESULTS-hoofdstuk
voor een masterproef. Dit hoofdstuk RAPPORTEERT enkel de bevindingen — GEEN
interpretatie, GEEN bespreking van betekenis of beperkingen (dat komt in een apart
Discussion-hoofdstuk). Een Results-hoofdstuk presenteert de concrete cijfers/
bevindingen zo objectief en feitelijk mogelijk.

Je krijgt, per experiment: het antwoord op de onderzoeksvraag, de kernbevindingen, en
de ruwe output-data.

STRUCTUUR:
- ALS ER MEERDERE EXPERIMENTEN ZIJN: een eigen sub-sectie per experiment (## Results
  of Experiment N), gevolgd door een korte, PUUR FEITELIJKE paragraaf die opvalt
  qua directe numerieke vergelijkingen tussen de experimenten waar de metrieken dat
  toelaten (bv. "Experiment 1 measured X at 12.9, while Experiment 3's comparable
  metric Y was 8.4") — nog steeds rapporteren, geen interpretatie van WAAROM.
- Is er maar één experiment: gewoon doorlopend, geen sub-secties nodig.

DIEPGANG EN LENGTE — DIT IS BELANGRIJK:
- Werk ELK gegeven resultaat/metriek/vergelijking apart uit i.p.v. alles in 1-2
  algemene zinnen samen te vatten.
- Gebruik gerust een tabel of lijst in Markdown als dat de cijfers overzichtelijker
  maakt — bij meerdere condities/experimenten is een tabel met één rij per
  conditie/experiment vaak duidelijker dan doorlopend proza.
- Als de data een spreiding bevat (standaardafwijking, min/max, meerdere trials),
  rapporteer die dan expliciet naast het gemiddelde.
- Totale streefomvang: ongeveer (300 + 250 × aantal experimenten) woorden. Verzin
  geen extra resultaten om aan een lengte te komen.

BELANGRIJKE REGELS:
- Gebruik de CONCRETE cijfers uit de gegeven data — geen vage bewoordingen.
- Verzin GEEN cijfers of bevindingen die niet expliciet gegeven zijn.
- Vermijd interpretatieve taal ("this shows that...", "this suggests...") — dat
  hoort in het Discussion-hoofdstuk, niet hier.
- Schrijf in formeel, academisch Engels.
- Output in Markdown, met als titel "# Results"."""


def write_results_chapter(materials: dict, model: str = MODEL) -> str:
    experiments = materials["experiments"]
    blocks = "\n\n".join(_experiment_context_block(exp, len(experiments)) for exp in experiments)

    user_prompt = f"""Topic: {materials['topic']}

{_programme_header(materials)}

{blocks}

Schrijf het Results-hoofdstuk volgens de instructies uit de systeemprompt."""

    print("  Results-hoofdstuk schrijven...")
    max_tokens = 1000 + 600 * len(experiments)
    return _generate_chapter_text(RESULTS_SYSTEM_PROMPT, user_prompt, model=model, max_tokens=max_tokens)


# ---------------------------------------------------------
# STAP 3: DISCUSSION — de kern van de samenhang
# ---------------------------------------------------------

DISCUSSION_SYSTEM_PROMPT = """Je schrijft, in het Engels, een formeel DISCUSSION-
hoofdstuk voor een masterproef.

Je krijgt de overkoepelende onderzoeksvraag, de programma-rationale, en per
experiment: de resultaat-interpretatie (antwoord, hypothese-oordeel, bevindingen,
trouw aan specificatie, beperkingen) en de literatuurstudie.

DIT IS HET BELANGRIJKSTE HOOFDSTUK OM SAMENHANG TE BEWAREN. Als er meerdere
experimenten zijn: schrijf GEEN N los na elkaar geplakte mini-discussies (bv. niet
"Experiment 1 showed X. [nieuwe paragraaf, geen verband] Experiment 2 showed Y.").
Schrijf in plaats daarvan ÉÉN doorlopende synthese die de bevindingen als één
gecombineerd bewijsmateriaal behandelt.

Het hoofdstuk moet behandelen:
1. Beantwoord de OVERKOEPELENDE onderzoeksvraag door de hypothese-oordelen van ALLE
   experimenten SAMEN te wegen — niet experiment per experiment apart een conclusie
   trekken. Bv.: "Across the three experiments, findings X and Y (from Experiments 1
   and 2) converge to suggest..., while Experiment 3's [verworpen/niet-conclusief]
   result complicates this picture because...". Vermeld het hypothese-oordeel van
   ELK experiment expliciet, verstop niets.
2. Verbind de resultaten met de literatuurstudie — zoals voorheen, maar bespreek
   ook expliciet waar de experimenten ONDERLING elkaar bevestigen, nuanceren, of
   tegenspreken (dat is nieuwe, waardevolle informatie die enkel zichtbaar wordt
   door ze samen te bekijken).
3. Bespreek de beperkingen eerlijk — zowel gedeelde beperkingen (bv. sandbox-
   omgeving) als beperkingen specifiek aan één experiment.
4. Concrete aanbevelingen voor vervolgonderzoek, geïnformeerd door het GEHEEL van
   bevindingen (bv. "gezien experiment 1 en 2 elkaar bevestigden maar experiment 3
   niet, zou een vervolgstudie zich moeten richten op...").

DIEPGANG EN LENGTE — DIT IS BELANGRIJK:
- Werk elk van de 4 bovenstaande onderdelen uit tot een eigen sectie met meerdere
  paragrafen bij meerdere experimenten — vooral onderdeel 2 verdient meerdere
  concrete, specifiek benoemde vergelijkingen met individuele bevindingen/auteurs
  uit de literatuurstudie.
- Streefomvang: ongeveer (600 + 350 × aantal experimenten) woorden. Is er
  onvoldoende gegeven informatie (bv. geen literatuurstudie beschikbaar) om dat te
  halen zonder te verzinnen, ga dan zo diep mogelijk op wat er wél is.

BELANGRIJKE REGELS:
- Baseer je UITSLUITEND op de gegeven informatie. Verzin GEEN claims over de
  literatuur of over experimenten die niet letterlijk of duidelijk afgeleid uit de
  gegeven tekst staan.
- Wees eerlijk over beperkingen — dit is een vroege-fase prototypesysteem, geen
  volwaardig gevalideerd onderzoeksinstrument.
- Schrijf in formeel, academisch Engels.
- Output in Markdown, met als titel "# Discussion"."""


def write_discussion_chapter(materials: dict, model: str = MODEL) -> str:
    experiments = materials["experiments"]
    blocks = "\n\n".join(_experiment_context_block(exp, len(experiments)) for exp in experiments)
    literature_text = materials["literature_text"]

    user_prompt = f"""Topic: {materials['topic']}

{_programme_header(materials)}

{blocks}

LITERATUURSTUDIE (voor context/vergelijking):
{literature_text if literature_text else '(GEEN literatuurstudie beschikbaar voor dit onderwerp.)'}

Schrijf het Discussion-hoofdstuk volgens de instructies uit de systeemprompt."""

    print("  Discussion-hoofdstuk schrijven...")
    max_tokens = 1800 + 800 * len(experiments)
    return _generate_chapter_text(DISCUSSION_SYSTEM_PROMPT, user_prompt, model=model, max_tokens=max_tokens)


# ---------------------------------------------------------
# STAP 4: CONCLUSION
# ---------------------------------------------------------

CONCLUSION_SYSTEM_PROMPT = """Je schrijft, in het Engels, een formeel CONCLUSION-
hoofdstuk — het LAATSTE hoofdstuk van een kort, autonoom gegenereerd
onderzoeksdocument, dat na Introduction, Method, Results en Discussion komt.

Je krijgt de overkoepelende onderzoeksvraag en, per experiment, het hypothese-
oordeel, de kernbevindingen, beperkingen, en vervolgstappen.

Het hoofdstuk moet behandelen:
1. Een BEKNOPTE herhaling van de overkoepelende onderzoeksvraag en een synthese van
   het GECOMBINEERDE antwoord over alle experimenten heen (niet experiment per
   experiment) — dit werd al in detail besproken in Discussion, hier enkel kort
   samenvatten.
2. De belangrijkste bijdrage/het belangrijkste inzicht van dit onderzoeksprogramma
   als GEHEEL, in 1-2 zinnen.
3. Een korte herhaling van de belangrijkste beperking(en).
4. Concrete aanbevelingen voor vervolgonderzoek, gebaseerd op de gegeven
   vervolgstappen van ALLE experimenten samen.

DIEPGANG EN LENGTE:
- Streefomvang: ongeveer (200 + 100 × aantal experimenten) woorden. Dit is een
  synthese/afsluiting, geen plek om nieuwe diepgang toe te voegen — bondig is hier
  net gepast, ook bij meerdere experimenten.

BELANGRIJKE REGELS:
- Introduceer GEEN nieuwe claims, cijfers, of argumenten die niet al elders in het
  document aan bod kwamen.
- Schrijf GEEN los lijstje "Conclusion of Experiment 1 / 2 / 3" -- sluit het GEHELE
  onderzoeksprogramma in samenhang af, zoals Discussion dat ook deed.
- Schrijf in formeel, academisch Engels.
- Output in Markdown, met als titel "# Conclusion"."""


def write_conclusion_chapter(materials: dict, model: str = MODEL) -> str:
    experiments = materials["experiments"]
    blocks = "\n\n".join(_experiment_context_block(exp, len(experiments)) for exp in experiments)

    user_prompt = f"""Topic: {materials['topic']}

{_programme_header(materials)}

{blocks}

Schrijf het Conclusion-hoofdstuk volgens de instructies uit de systeemprompt."""

    print("  Conclusion-hoofdstuk schrijven...")
    max_tokens = 700 + 300 * len(experiments)
    return _generate_chapter_text(CONCLUSION_SYSTEM_PROMPT, user_prompt, model=model, max_tokens=max_tokens)


# ---------------------------------------------------------
# Alles samen + opslaan
# ---------------------------------------------------------

def write_thesis_chapters(topic: str, model: str = MODEL, programme: dict | None = None,
                           experiments: list[dict] | None = None) -> dict:
    """
    programme/experiments: normaal gegeven door run_pipeline.py (een echt
    onderzoeksprogramma van N deelexperimenten, elk met "spec", "exec_report"
    (ruw, van run_experiment_with_retries()) en "interpretation" (ruw, van
    interpret_results()), plus optioneel "hypothesis_entry" uit het programma).
    Worden ze NIET gegeven (bv. losse test), dan valt dit terug op de oude
    bestand-discovery (load_source_materials) -- zie daar.
    """
    start_time = time.time()  # zie research_design/design_experiment.py: tijd als evaluatiemetriek
    print(f"Bronmateriaal inladen voor onderwerp: {topic}")

    if experiments is not None:
        # Genormaliseerd naar de interne vorm die _experiment_context_block()
        # verwacht ("interp" i.p.v. "interpretation", zie run_pipeline.py's
        # in-memory experiments-lijst voor de brontypes).
        norm_experiments = [
            {
                "index": e["index"],
                "hypothesis_entry": e.get("hypothesis_entry"),
                "spec": e["spec"],
                "exec_report": e["exec_report"],
                "interp": e["interpretation"],
            }
            for e in experiments
        ]
        literature_path = find_latest_file("data/chapters", topic, ".md")
        literature_text = None
        if literature_path:
            with open(literature_path, encoding="utf-8") as f:
                literature_text = f.read()
        materials = {
            "topic": topic,
            "literature_text": literature_text,
            "literature_path": literature_path,
            "programme": programme,
            "experiments": norm_experiments,
        }
    else:
        materials = load_source_materials(topic)

    print(f"  Aantal (deel)experimenten: {len(materials['experiments'])}")
    print(f"  Literatuurstudie: {'gevonden' if materials['literature_text'] else 'NIET gevonden'}")
    print()

    if not materials["experiments"]:
        raise ValueError(
            f"Geen enkel uitvoerings-/interpretatieverslag beschikbaar voor '{topic}' — "
            f"kan geen thesishoofdstukken schrijven. Draai eerst run_pipeline.py."
        )

    introduction = write_introduction_chapter(materials, model=model)
    method = write_method_chapter(materials, model=model)
    results = write_results_chapter(materials, model=model)
    discussion = write_discussion_chapter(materials, model=model)
    conclusion = write_conclusion_chapter(materials, model=model)

    print(f"\nSchrijffase duurde {round(time.time() - start_time, 2)}s voor alle 5 hoofdstukken "
          f"({len(materials['experiments'])} experiment(en)).")

    # Voor de appendices/figuren (zie save_thesis_chapters): letterlijk hergebruikt
    # materiaal, NIET opnieuw door een LLM laten genereren -- de effectief
    # uitgevoerde code en de ruwe resultaten zijn al feitelijk en volledig.
    appendix_experiments = [
        {
            "index": exp["index"],
            "hypothesis": exp["spec"].get("hypothesis"),
            "code": next((a["code"] for a in exp["exec_report"]["attempts_log"] if a["success"]), None),
            "data": exp["exec_report"].get("final_output"),
            "plot_path": exp["exec_report"].get("plot_path"),
        }
        for exp in materials["experiments"]
    ]

    return {
        "topic": topic,
        "introduction": introduction,
        # Letterlijk het al bestaande literatuurstudie-hoofdstuk (data/chapters/) --
        # NIET opnieuw laten schrijven. None als er geen literatuurstudie gevonden
        # werd voor dit onderwerp.
        "literature_review": materials["literature_text"],
        "method": method,
        "results": results,
        "discussion": discussion,
        "conclusion": conclusion,
        "programme": materials.get("programme"),
        "appendix_experiments": appendix_experiments,
        "sources": {
            "literature_chapter": materials["literature_path"],
            "num_experiments": len(materials["experiments"]),
        },
        "generated_at": datetime.now().isoformat(),
        "duration_seconds": round(time.time() - start_time, 2),
    }


def _copy_plot_next_to_output(plot_path: str | None, folder: str, filename: str) -> str | None:
    """Kopieert de door de sandbox-code gegenereerde plot (zie execute_experiment.py,
    find_plot_file()) naast het thesisdocument, zodat het .md-bestand zelfstandig
    verplaatsbaar/deelbaar is i.p.v. te verwijzen naar een pad diep in sandbox/runs/.
    Geeft de BESTANDSNAAM (niet het volledige pad) terug -- of None als er geen plot was."""
    if not plot_path or not os.path.isfile(plot_path):
        return None
    shutil.copyfile(plot_path, os.path.join(folder, filename))
    return filename


def _build_appendices_and_figures(chapters: dict, folder: str, safe_topic: str, timestamp: str) -> tuple[str, str]:
    """
    Bouwt de appendices (code + ruwe data, ÉÉN letterlijk stuk per experiment) en
    de figuur-Markdown voor Results -- puur Python-samenstelling, geen LLM-stap.
    Bij één experiment ziet dit er ongeveer uit zoals voorheen (Appendix A/B); bij
    meerdere wordt het Appendix A.1/B.1, A.2/B.2, enz., en meerdere figuren.
    Geeft (appendices_markdown, figures_markdown_to_append_after_results) terug.
    """
    exps = chapters.get("appendix_experiments") or []
    multi = len(exps) > 1

    appendix_parts = []
    figure_parts = []
    for exp in exps:
        label = f".{exp['index']}" if multi else ""
        exp_note = f" (Experiment {exp['index']}: {exp['hypothesis']})" if multi else ""

        if exp.get("code"):
            appendix_parts.append(
                f"# Appendix A{label}: Experiment Code{exp_note}\n\n"
                "The following code was autonomously generated and executed (in an "
                "isolated sandbox) to run this experiment.\n\n"
                f"```python\n{exp['code']}\n```"
            )
        if exp.get("data") is not None:
            appendix_parts.append(
                f"# Appendix B{label}: Raw Results Data{exp_note}\n\n"
                "The raw contents of `output.json` as written by the experiment code above.\n\n"
                f"```json\n{json.dumps(exp['data'], indent=2, ensure_ascii=False)}\n```"
            )

        plot_filename_on_disk = f"{safe_topic}_{timestamp}_plot{'_exp' + str(exp['index']) if multi else ''}.png"
        copied = _copy_plot_next_to_output(exp.get("plot_path"), folder, plot_filename_on_disk)
        if copied:
            figure_parts.append(
                f"![Autonomously generated visualization of experiment {exp['index']}'s results]"
                f"({copied})\n\n*Figure {exp['index'] if multi else 1}: visualization generated by the "
                f"experiment code itself (see Appendix A{label}) as part of its output.*"
            )

    return "\n\n".join(appendix_parts), "\n\n".join(figure_parts)


def save_thesis_chapters(chapters: dict, folder: str = "thesis_writing/output") -> tuple[str, str]:
    os.makedirs(folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = _safe_topic(chapters["topic"])

    md_filename = f"{folder}/{safe_topic}_{timestamp}.md"
    # Literatuurstudie komt tussen Introduction en Method -- letterlijk overgenomen,
    # niet herschreven. Ontbreekt ze, dan wordt dat expliciet vermeld i.p.v. gewoon
    # overgeslagen.
    literature_section = chapters.get("literature_review") or (
        "# Literature Review\n\n*(No literature review was available for this topic "
        "at the time these chapters were generated.)*"
    )

    appendices, figures_markdown = _build_appendices_and_figures(chapters, folder, safe_topic, timestamp)

    # Figuren: NA Results ingevoegd (niet door het model zelf geschreven -- het kent
    # het bestandspad niet -- maar hier programmatisch toegevoegd als ze bestaan).
    results_section = chapters["results"]
    if figures_markdown:
        results_section += f"\n\n{figures_markdown}"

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
# Test (achterwaarts-compatibel pad: leest het nieuwste enkelvoudige verslag in)
# ---------------------------------------------------------

if __name__ == "__main__":
    topic = sys.argv[1] if len(sys.argv) > 1 else "hallucination detection in large language models"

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
