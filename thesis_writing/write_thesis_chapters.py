import os
import re
import sys
import json
import time
import glob
import shutil
from datetime import datetime
from dotenv import load_dotenv

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from llm_providers import get_client_and_model  # noqa: E402
import paths  # noqa: E402
from llm_text import compact_code, compact_output, llm_json, llm_text, uses_responses_api  # noqa: E402
from fact_sheet import (EXECUTION_ENVIRONMENT_FACTS, NumberIndex, build_fact_sheet,  # noqa: E402
                        fact_sheet_source_text, format_facts, verdict_label)
from chapter_plans import (STYLE, check_and_revise, conclusion_section, discussion_preparation,  # noqa: E402
                           discussion_sections, introduction_section, method_sections, programme_overview,
                           reliable_evidence, results_sections)
from writing_checks import Context, summarize_log, write_sections_parallel  # noqa: E402

# Zie interpretation/interpret_results.py voor waarom dit nodig is: de Windows-
# console-encoding kan anders crashen op bepaalde Unicode-tekens in AI-tekst.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

load_dotenv()

# Zie llm_providers.py: welke provider/model de "thesis_writing"-stap gebruikt,
# staat daar centraal ingesteld.
client, MODEL = get_client_and_model("thesis_writing")
# Gestructureerd schrijven (27 okt 2026): feiten uit code/output halen en tekst controleren gebeuren door een
# apart, sterker model (zie llm_providers.py, EVALUATION_STAGE_OVERRIDES).
facts_client, FACTS_MODEL = get_client_and_model("thesis_facts")
check_client, CHECK_MODEL = get_client_and_model("thesis_checks")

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
    execution_path = find_latest_file(paths.EXECUTION, topic, ".json")
    interpretation_path = find_latest_file(paths.INTERPRETATION, topic, ".json")
    literature_path = find_latest_file(paths.CHAPTERS, topic, ".md")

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

def _strip_wrapping_code_fence(text: str) -> str:
    """Soms verpakt het model zijn VOLLEDIGE antwoord onverwacht in een
    Markdown-codeblok (```markdown ... ``` of gewoon ``` ... ```), ondanks de
    instructie om gewoon IN Markdown te schrijven (niet: een codeblok MET
    Markdown erin) -- gezien in de praktijk bij de Abstract-generatie. Haalt
    zo'n omhullend hek weg als het aanwezig is. Raakt NOOIT een codeblok dat het
    model bewust ALS ONDERDEEL van de inhoud zelf schreef (bv. een losstaand
    ```python```-blok halverwege een hoofdstuk) -- enkel een hek dat het HELE
    antwoord omvat én waarvan de inhoud er nog als een normaal hoofdstuk
    uitziet (begint met '#')."""
    stripped = text.strip()
    if not stripped.startswith("```") or not stripped.endswith("```"):
        return text
    first_newline = stripped.find("\n")
    if first_newline == -1:
        return text
    inner = stripped[first_newline + 1: -3].strip()
    return inner if inner.startswith("#") else text


def _generate_chapter_text(system_prompt: str, user_prompt: str, model: str = MODEL,
                            max_retries: int = 2, max_tokens: int = 2000) -> str:
    if uses_responses_api(model):  # redeneermodellen: Responses-API (zie llm_text.py)
        try:
            return _strip_wrapping_code_fence(llm_text(client, model, system_prompt, user_prompt,
                                                       max_tokens=max_tokens, max_retries=max_retries))
        except RuntimeError as e:
            raise RuntimeError(f"Kon hoofdstuk niet genereren na {max_retries + 1} pogingen: {e}")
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
            text = _strip_wrapping_code_fence(response.choices[0].message.content.strip())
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

# Budget per experiment in de hoofdstuk-prompts (26 okt 2026: met 3 experimenten was de volledige ruwe
# output ~250k tekens en overschreed de Method-prompt de 128k-tokencontext van gpt-4o). De volledige
# code en output staan sowieso ongewijzigd in de appendix; de prompts krijgen een compacte versie.
MAX_OUTPUT_CHARS_PER_EXPERIMENT = 12000
MAX_CODE_CHARS_PER_EXPERIMENT = 12000


def _compact_output(output, max_chars: int = MAX_OUTPUT_CHARS_PER_EXPERIMENT) -> str:
    return compact_output(output, max_chars=max_chars)


def _compact_code(code: str, max_chars: int = MAX_CODE_CHARS_PER_EXPERIMENT) -> str:
    return compact_code(code, max_chars=max_chars)


def _experiment_context_block(exp: dict, total: int) -> str:
    spec = exp["spec"]
    exec_report = exp["exec_report"]
    interp = exp["interp"]
    data_resource = exec_report.get("data_resource")
    successful_attempt = next((a for a in exec_report["attempts_log"] if a["success"]), None)
    relation = (exp.get("hypothesis_entry") or {}).get("relation_to_other_hypotheses")
    origin = (exp.get("hypothesis_entry") or {}).get("origin")
    if origin == "adapted":
        relation = f"Vervolgexperiment, gemotiveerd door experiment {exp['hypothesis_entry'].get('motivated_by_experiment')}: {relation}"
    elif origin == "redesign":
        relation = (f"Herontwerp van experiment {exp['hypothesis_entry'].get('redesign_of_experiment')} (die meting was "
                    f"ongeldig): {exp['hypothesis_entry'].get('redesign_guidance', '')}")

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
{_compact_code(successful_attempt['code']) if successful_attempt else '(geen geslaagde poging beschikbaar)'}

Experiment geslaagd: {interp['experiment_succeeded']}
Antwoord op de onderzoeksvraag: {interp['answer_to_research_question']}
Hypothese-oordeel: {verdict['verdict']} — {verdict['explanation']}
Kernbevindingen: {interp['key_findings']}
Trouw aan specificatie: {fidelity['assessment']} — {fidelity['explanation']}
Beperkingen: {interp['limitations']}
Vertrouwen/voorbehoud: {interp['confidence_caveat']}
Voorgestelde vervolgstappen: {interp['suggested_next_steps']}
Ruwe output-data (compact; lange lijsten ingekort): {_compact_output(exec_report.get('final_output')) if exec_report.get('final_output') else '(niet beschikbaar)'}
"""


def _programme_header(materials: dict) -> str:
    programme = materials.get("programme")
    n = len(materials["experiments"])
    if not programme:
        return f"Dit onderzoek bestaat uit {n} experiment (geen apart onderzoeksprogramma, ouder/enkelvoudig ontwerp)."
    header = f"""Overkoepelende onderzoeksvraag: {programme['overarching_question']}
Programma-rationale (waarom deze {n} deelhypotheses samen een zinvol geheel vormen): {programme['programme_rationale']}"""
    # Adaptief programma (sinds 26 okt 2026, zie research_design/research_director.py): de experimenten
    # liepen NA elkaar en na elk experiment besliste het systeem wat er volgde.
    if programme.get("executed_hypotheses"):
        lines = [f"\nADAPTIEF VERLOOP: het programma plande {len(programme['hypotheses'])} deelhypothese(s) als "
                 f"bovengrens; de experimenten werden NA ELKAAR uitgevoerd en na elk experiment besliste het "
                 f"systeem (de 'onderzoeksdirecteur') of het stopte, de volgende geplande hypothese volgde, die "
                 f"verving door een vervolghypothese op basis van de resultaten, of -- enkel bij een ongeldige "
                 f"meting -- dezelfde hypothese met een nieuwe opzet herdeed. Uitgevoerd:"]
        lines += [f"- Experiment {h['index']} ({h['origin']}): {h['hypothesis']}" for h in programme["executed_hypotheses"]]
        for d in programme.get("director_decisions") or []:
            lines.append(f"- Beslissing na experiment {d['after_experiment']}: {d['decision']} -- {d.get('rationale', '')}")
        header += "\n".join(lines)
    return header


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
5. Staat er een ADAPTIEF VERLOOP in de gegeven informatie: beschrijf in de inleidende
   alinea dat de experimenten na elkaar liepen en dat na elk experiment op basis van
   de resultaten beslist werd wat volgde, en leg per vervolgexperiment uit WAAROM het
   kwam (de gegeven beslissing en motivering). Een herontwerp ("redesign") eerlijk
   benoemen als een nieuwe poging omdat de vorige meting ongeldig was.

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
# STAP 5: SOCIETAL REFLECTION (nieuw, 9 september 2026)
# ---------------------------------------------------------
# Vult een echte hiaat op tegen de officiële FEA-layout (zie hieronder) EN tegen
# de rubric: "Reflection" (duurzaamheid/internationale context/ethische
# implicaties, grading/rubric.py) is een TOEPASBAAR criterium -- vóór deze
# toevoeging genereerde de pipeline hier gewoonweg niets voor, en werd dat
# eerlijk als ontbrekend hoofdstuk beoordeeld (zie rubric.py's oude
# note_for_ai_context, ondertussen bijgewerkt). Komt, per de officiële FEA-
# layout ("11. Chapter X: societal reflection"), NA Conclusion en VOOR
# References -- als eigen, apart genummerd hoofdstuk, 1 tot 3 pagina's.

REFLECTION_SYSTEM_PROMPT = """Je schrijft, in het Engels, een formeel "Societal
Reflection"-hoofdstuk voor een masterproef — een verplicht onderdeel volgens de
officiële lay-out van de Faculteit Ingenieurswetenschappen en Architectuur (UGent):
een reflectie op het eigen onderzoeksonderwerp en de gekozen methodologie vanuit
verschillende invalshoeken, zoals duurzaamheid, internationale context, en
ethische implicaties.

Je krijgt het onderwerp, de overkoepelende onderzoeksvraag, en per experiment de
kernbevindingen en het hypothese-oordeel.

DIT MOET EEN ECHTE, SPECIFIEKE REFLECTIE ZIJN — GEEN GENERIEK, INWISSELBAAR
BOILERPLATE-HOOFDSTUK dat over eender welk onderzoek zou kunnen gaan. Baseer elk
punt concreet op DIT onderwerp en DEZE bevindingen. Behandel expliciet:

1. DUURZAAMHEID: wat is de reële rekenkundige/energie-voetafdruk van dit
   specifieke type onderzoek (bv. de sandbox-experimenten, de LLM-aanroepen voor
   elke stap van de pipeline zelf)? Is dit onderzoeksonderwerp an sich relevant
   voor duurzaamheid (bv. gaat het over efficiëntere algoritmes/systemen die
   elders rekenkracht besparen), of net niet?
2. INTERNATIONALE CONTEXT: is dit onderzoeksgebied/deze methode universeel
   toepasbaar, of afhankelijk van taal/infrastructuur/beschikbare data die niet
   overal gelijk beschikbaar is? Speelt open science/reproduceerbaarheid
   (bv. het gebruik van publiek beschikbare literatuur en tools) hier een rol?
3. ETHISCHE IMPLICATIES — EN DIT IS HET MEEST SPECIFIEKE PUNT VOOR DIT WERK:
   dit onderzoek werd niet enkel UITGEVOERD maar ook ONTWORPEN en GEÏNTERPRETEERD
   volledig autonoom door een AI-systeem, zonder menselijke tussenkomst tijdens de
   uitvoering. Reflecteer eerlijk op wat dat betekent: welke garanties heeft een
   lezer (nog) niet over de betrouwbaarheid van autonoom AI-gegenereerd
   wetenschappelijk werk? Wat is de rol van menselijk toezicht/validatie
   VOORDAT resultaten als betrouwbaar zouden mogen gelden? Is er een risico dat
   een AI-systeem zelfverzekerder klinkt dan de resultaten rechtvaardigen?

Sluit af met concrete suggesties voor verbetering (bv. wat er nodig zou zijn om
dit soort onderzoek verantwoord op te schalen).

DIEPGANG EN LENGTE:
- Streefomvang: 1 tot 3 pagina's, ongeveer 500-900 woorden — kort maar met een
  ECHTE, kritische analyse per punt, geen oppervlakkige opsomming.

BELANGRIJKE REGELS:
- Baseer je UITSLUITEND op het gegeven onderwerp/bevindingen. Verzin GEEN
  specifieke duurzaamheids-/ethiekfeiten die niet logisch afleidbaar zijn uit wat
  gegeven is.
- Wees kritisch en specifiek, geen vage algemeenheden die op elk onderzoek van
  toepassing zouden zijn.
- Schrijf in formeel, academisch Engels.
- Output in Markdown, met als titel "# Societal Reflection"."""


def write_reflection_chapter(materials: dict, model: str = MODEL) -> str:
    experiments = materials["experiments"]
    findings_block = "\n\n".join(
        f"Experiment {exp['index']}: hypothese-oordeel {exp['interp']['hypothesis_verdict']['verdict']}; "
        f"kernbevindingen: {exp['interp']['key_findings']}"
        for exp in experiments
    )

    user_prompt = f"""Topic: {materials['topic']}

{_programme_header(materials)}

BEVINDINGEN PER EXPERIMENT:
{findings_block}

Schrijf het Societal Reflection-hoofdstuk volgens de instructies uit de systeemprompt."""

    print("  Societal Reflection-hoofdstuk schrijven...")
    return _generate_chapter_text(REFLECTION_SYSTEM_PROMPT, user_prompt, model=model, max_tokens=1200)


# ---------------------------------------------------------
# STAP 6: ABSTRACT + EXTENDED ABSTRACT (nieuw, 9 september 2026)
# ---------------------------------------------------------
# Beide worden pas geschreven NADAT alle andere hoofdstukken al bestaan --
# ze zijn per definitie een CONDENSATIE van al gegenereerde, feitelijke tekst,
# geen nieuwe bron van claims. Dat is bewust: het voorkomt dat de abstract iets
# beweert dat achteraf niet met de rest van het document overeenkomt.

ABSTRACT_SYSTEM_PROMPT = """Je schrijft de "Abstract" van een masterproef, volgens
de officiële eisen van de Faculteit Ingenieurswetenschappen en Architectuur (UGent):
MAXIMAAL één pagina, en bevat minstens:
- De titel/kerninformatie van het werk (onderwerp), in je eigen formulering;
- Een beknopte beschrijving van de volledige masterproef, van ONGEVEER 15 TOT 20
  REGELS (niet meer) — dus kort: onderwerp, aanpak, belangrijkste bevinding(en),
  conclusie;
- 3 tot 5 goedgekozen kernwoorden ("Keywords: ...") die het onderwerp best
  beschrijven.

Je krijgt de VOLLEDIGE, al geschreven hoofdstukken van de masterproef (Introduction
t/m Conclusion). Dit is een CONDENSATIE van wat daar al staat — introduceer GEEN
nieuwe claims, cijfers, of bevindingen die niet letterlijk al in die hoofdstukken
staan.

BELANGRIJKE REGELS:
- Streng bondig: 15-20 regels tekst, geen woord meer dan nodig.
- Schrijf in formeel, academisch Engels.
- Output in Markdown, met als titel "# Abstract", gevolgd door de beschrijving,
  gevolgd door een regel die begint met "**Keywords:** " en dan de kernwoorden,
  kommagescheiden."""


def write_abstract(materials: dict, chapters: dict, model: str = MODEL) -> str:
    user_prompt = f"""Topic: {materials['topic']}

VOLLEDIGE HOOFDSTUKKEN (samenvatten, niets nieuws toevoegen):

{chapters['introduction']}

{chapters['method']}

{chapters['results']}

{chapters['discussion']}

{chapters['conclusion']}

Schrijf de Abstract volgens de instructies uit de systeemprompt."""

    print("  Abstract schrijven...")
    return _generate_chapter_text(ABSTRACT_SYSTEM_PROMPT, user_prompt, model=model, max_tokens=600)


EXTENDED_ABSTRACT_SYSTEM_PROMPT = """Je schrijft de "Extended Abstract" van een
masterproef, volgens de officiële eisen van de Faculteit Ingenieurswetenschappen en
Architectuur (UGent): een ZELFSTANDIG LEESBAAR, verkort artikel van 2 tot 6
pagina's (ongeveer 1000-2000 woorden) dat het volledige onderzoek samenvat — een
lezer die ALLEEN dit stuk leest, moet het onderzoek volledig kunnen begrijpen
(vraag, aanpak, resultaten, conclusie), zonder de rest van de masterproef nodig te
hebben.

Je krijgt de VOLLEDIGE, al geschreven hoofdstukken van de masterproef. Dit is een
CONDENSATIE — introduceer GEEN nieuwe claims, cijfers, of bevindingen die niet
letterlijk al in die hoofdstukken staan.

STRUCTUUR (zoals een kort conferentie-paper, met genummerde secties):
1. Introduction — onderzoeksvraag + motivatie, kort
2. Methodology — hoe het/de experiment(en) ontworpen en uitgevoerd werd(en)
3. Results — de concrete kernresultaten
4. Discussion and Conclusion — wat betekenen de resultaten, en het antwoord op de
   onderzoeksvraag

BELANGRIJKE REGELS:
- Dit moet ECHT zelfstandig leesbaar zijn — herhaal daarom kort de essentiële
  context uit Introduction/Method, i.p.v. er zomaar naar te verwijzen.
- Verzin GEEN nieuwe informatie t.o.v. de gegeven hoofdstukken.
- Schrijf in formeel, academisch Engels.
- Output in Markdown, met als titel "# Extended Abstract", en genummerde
  sub-kopjes ("## 1. Introduction", enz.)."""


def write_extended_abstract(materials: dict, chapters: dict, model: str = MODEL) -> str:
    user_prompt = f"""Topic: {materials['topic']}

VOLLEDIGE HOOFDSTUKKEN (condenseren tot een zelfstandig leesbaar verkort artikel):

{chapters['introduction']}

{chapters['method']}

{chapters['results']}

{chapters['discussion']}

{chapters['conclusion']}

Schrijf de Extended Abstract volgens de instructies uit de systeemprompt."""

    print("  Extended Abstract schrijven...")
    return _generate_chapter_text(EXTENDED_ABSTRACT_SYSTEM_PROMPT, user_prompt, model=model, max_tokens=3000)


# ---------------------------------------------------------
# STAP 7: LIJST VAN AFKORTINGEN (optioneel, mechanisch gegrond -- nieuw)
# ---------------------------------------------------------
# De officiële lay-out maakt dit ONDERDEEL EXPLICIET OPTIONEEL ("only added if
# necessary"). I.p.v. een fragiele regex-heuristiek (te veel valse positieven op
# bv. modelnamen/getallen) laten we een kleine, strikt gegronde LLM-pas de
# volledige hoofdtekst scannen: enkel afkortingen die LETTERLIJK in de tekst
# voorkomen mogen opgenomen worden, en een lege lijst is een geldig antwoord.

ABBREVIATIONS_SYSTEM_PROMPT = """Je krijgt de volledige hoofdtekst van een
masterproef (Introduction t/m Societal Reflection). Maak een "List of
Abbreviations and Symbols" -- maar ENKEL als die nuttig is.

REGELS:
- Neem ENKEL afkortingen/symbolen op die LETTERLIJK in de gegeven tekst
  voorkomen. Verzin er GEEN.
- Sla veelvoorkomende, algemeen bekende afkortingen over die geen uitleg nodig
  hebben (bv. "AI", "CPU", "URL") -- neem enkel op wat een lezer die niet
  gespecialiseerd is in dit specifieke deelgebied ECHT zou moeten opzoeken
  (bv. specifieke methode-/model-/dataset-afkortingen die in de tekst worden
  geïntroduceerd).
- Is er NIETS dat deze drempel haalt, geef dan een LEGE lijst terug -- dat is een
  volkomen geldig antwoord, deze sectie is officieel optioneel.

Antwoord UITSLUITEND met geldige JSON in dit formaat:
{
  "abbreviations": [
    {"abbreviation": "...", "expansion": "..."},
    ...
  ]
}"""


def extract_abbreviations(full_text: str, model: str = MODEL, max_retries: int = 2) -> list[dict]:
    user_prompt = f"""Volledige hoofdtekst:

{full_text}

Maak de lijst van afkortingen/symbolen volgens de instructies uit de systeemprompt."""

    for attempt in range(max_retries + 1):
        try:
            result = llm_json(client, model, ABBREVIATIONS_SYSTEM_PROMPT, user_prompt, max_tokens=800,
                              effort="low", max_retries=0)
            abbrevs = result.get("abbreviations", [])
            if not isinstance(abbrevs, list):
                raise ValueError("'abbreviations' is geen lijst")
            return abbrevs
        except Exception as e:
            if attempt < max_retries:
                print(f"    Afkortingenlijst poging {attempt + 1} mislukt ({e}), probeer opnieuw...")
                time.sleep(3)
            else:
                # Optioneel onderdeel -- nooit de hele run laten falen hierop.
                print(f"    Afkortingenlijst kon niet gegenereerd worden ({e}), sectie wordt overgeslagen.")
                return []


# ---------------------------------------------------------
# Front-matter: titelpagina, inhoudstafel, lijst van figuren (puur Python,
# GEEN LLM-stap -- mechanische samenstelling op basis van wat al gegenereerd is)
# ---------------------------------------------------------

FEA_LAYOUT_SOURCE = (
    "https://www.ugent.be/ea/en/education/master-dissertation/"
    "note-lay-out-masters-dissertations.pdf"
)

CHAPTER_TITLES = [
    "Introduction", "Literature Review", "Method", "Results",
    "Discussion", "Conclusion", "Societal Reflection",
]


def _slugify_anchor(heading_text: str) -> str:
    """Benadert GitHub-achtige Markdown-anchors (lowercase, spaties -> streepjes,
    interpunctie weg) -- goed genoeg voor een intern klikbare inhoudstafel in een
    .md-bestand, geen pixel-perfecte garantie voor elke Markdown-renderer."""
    slug = heading_text.strip().lower()
    slug = re.sub(r"[^\w\s-]", "", slug)
    slug = re.sub(r"\s+", "-", slug)
    return slug


def _set_chapter_heading(chapter_markdown: str, number: int, title: str) -> str:
    """Vervangt de eerste regel (de eigen, ongenummerde titel die elk write_*_
    chapter()-hoofdstuk zelf al schrijft, bv. '# Introduction') door een
    genummerde hoofdstuktitel -- conform de FEA-eis dat elk hoofdstuk een
    Arabisch cijfer + korte titel krijgt (zie 'Numbering' in de officiële
    lay-out). Werkt ook op de literatuurstudie, geschreven door een aparte
    submodule (literature/generate_chapter.py) met een eigen titelformaat."""
    stripped = chapter_markdown.lstrip()
    lines = stripped.split("\n", 1)
    rest = lines[1] if len(lines) > 1 else ""
    new_heading = f"# Chapter {number}: {title}"
    if lines[0].startswith("#"):
        return f"{new_heading}\n{rest}"
    return f"{new_heading}\n\n{stripped}"


def _build_title_page(chapters: dict) -> str:
    programme = chapters.get("programme")
    title = (programme or {}).get("overarching_question") or chapters["topic"].capitalize()
    n = len(chapters.get("appendix_experiments") or [])

    return f"""# {title}

**Ghent University — Faculty of Engineering and Architecture**

**Autonomously generated research document**

Topic: {chapters['topic']}
Number of sub-experiments: {n}
Generated: {datetime.now().strftime('%d %B %Y')}

---

### About this document

This document was generated **entirely autonomously**, end to end, by an AI
research system — including the literature review, the research programme and
experiment design, the experiment execution and interpretation, and the writing
of every chapter below. No human intervened in its content during generation.

This is a demonstration artifact produced by that autonomous system, developed as
part of a student's own master's dissertation project *about* building such a
system (Faculty of Engineering and Architecture, Ghent University). **It is not
an officially submitted UGent master's dissertation.**

Its section structure follows the Faculty's official
["Lay-out of the Master's Dissertation"]({FEA_LAYOUT_SOURCE}) guidelines, adapted
for a digitally generated demonstration document rather than an actual submission
to Plato. Administrative components that presuppose an individual human author and
an actual submission/oral defense — the statement of confidentiality, a personal
preface/acknowledgements, and the "permission for use on loan" declaration — are
therefore intentionally **omitted** rather than fabricated with no basis."""


def _build_table_of_contents(section_titles: list[str]) -> str:
    lines = ["# Contents", ""]
    for title in section_titles:
        lines.append(f"- [{title}](#{_slugify_anchor(title)})")
    return "\n".join(lines)


def _build_list_of_figures(figure_entries: list[dict]) -> str | None:
    if not figure_entries:
        return None
    lines = ["# List of Figures", ""]
    for entry in figure_entries:
        lines.append(f"- Figure {entry['number']}: {entry['caption']}")
    return "\n".join(lines)


def _build_list_of_abbreviations(abbreviations: list[dict]) -> str | None:
    if not abbreviations:
        return None
    lines = ["# List of Abbreviations and Symbols", ""]
    for entry in abbreviations:
        lines.append(f"- **{entry['abbreviation']}** — {entry['expansion']}")
    return "\n".join(lines)


def _split_literature_and_references(literature_text: str | None) -> tuple[str | None, str | None]:
    """Het opgeslagen literatuurstudie-bestand bevat de hoofdtekst GEVOLGD DOOR
    een '## References'-blok (zie literature/literature_chapter.py,
    format_references() + run_pipeline.py, _write_and_save_literature_chapter()).
    Splitst dat in (hoofdtekst, referentieblok) zodat de referenties -- conform
    de officiële FEA-layout -- helemaal op het EINDE van het samengevoegde
    document kunnen komen i.p.v. meteen na de literatuurstudie."""
    if not literature_text:
        return None, None
    marker = "\n## References"
    idx = literature_text.find(marker)
    if idx == -1:
        return literature_text, None
    body = literature_text[:idx].rstrip() + "\n"
    references_block = literature_text[idx:].strip().replace("## References", "# References", 1)
    return body, references_block


def _evidence_table_for(literature_path: str | None) -> list[dict]:
    """De bewijstabel van de literatuurstudie (<hoofdstuk>_evidence.json, zie literature/generate_chapter.py)."""
    if not literature_path:
        return []
    path = literature_path[:-3] + "_evidence.json" if literature_path.endswith(".md") else None
    if not path or not os.path.isfile(path):
        return []
    with open(path, encoding="utf-8") as f:
        table = json.load(f)
    return table if isinstance(table, list) else []


def _write_structured_chapters(materials: dict, literature_body: str | None, model: str = MODEL) -> dict:
    """Gestructureerd schrijven (27 okt 2026, zie fact_sheet.py, chapter_plans.py, writing_checks.py):
    feitenfiche per experiment -> Discussion-voorbereiding -> alle secties parallel geschreven en
    gecontroleerd -> hoofdstukken samengesteld in vaste volgorde."""
    from concurrent.futures import ThreadPoolExecutor
    experiments = materials["experiments"]
    programme = materials.get("programme")

    print(f"  Gestructureerd schrijven: schrijfmodel {model}, feitenmodel {FACTS_MODEL}, controlemodel {CHECK_MODEL}")
    with ThreadPoolExecutor(max_workers=3) as pool:
        sheets = list(pool.map(lambda e: build_fact_sheet(e, programme, facts_client, FACTS_MODEL), experiments))

    evidence = reliable_evidence(_evidence_table_for(materials.get("literature_path")))
    base_sources = [fact_sheet_source_text(s) for s in sheets] + [
        json.dumps(programme or {}, ensure_ascii=False), " ".join(EXECUTION_ENVIRONMENT_FACTS)]
    exp_index = NumberIndex(*base_sources)
    lit_index = NumberIndex(*base_sources, literature_body or "", json.dumps(evidence, ensure_ascii=False))
    ctx = Context(client=client, writer_model=model, check_client=check_client, check_model=CHECK_MODEL,
                  number_index=exp_index, style=STYLE,
                  verdicts={s["index"]: verdict_label(s["pipeline"]["judge_verdict"]) for s in sheets})

    prep = discussion_preparation(materials, sheets, evidence, ctx)

    plan = {
        "method": method_sections(materials, sheets, exp_index),
        "results": results_sections(sheets, exp_index),
        "discussion": discussion_sections(materials, sheets, prep, evidence, lit_index),
        "introduction": [introduction_section(materials, sheets, evidence, literature_body, lit_index)],
        "conclusion": [conclusion_section(materials, sheets, prep, exp_index)],
    }
    all_sections = [s for sections in plan.values() for s in sections]
    print(f"  {len(all_sections)} secties schrijven en controleren (parallel)...")
    written = write_sections_parallel(all_sections, ctx, workers=8)

    def chapter(title: str, key: str, intro: str = "") -> str:
        body = "\n\n".join(written[s.key] for s in plan[key])
        return f"# {title}\n\n" + (f"{intro}\n\n" if intro else "") + body

    n = len(sheets)
    results_intro = (f"This chapter reports the outcomes of the {n} experiments in the order in which they were "
                     f"executed; their interpretation follows in the Discussion." if n > 1 else
                     "This chapter reports the outcomes of the experiment; their interpretation follows in the "
                     "Discussion.")
    summary_facts = (programme_overview(materials, sheets, with_results=True) + "\n\n"
                     + "\n\n".join(format_facts(s, sections=["data", "results"]) for s in sheets))
    return {
        "introduction": chapter("Introduction", "introduction"),
        "method": chapter("Method", "method"),
        "results": chapter("Results", "results", results_intro),
        "discussion": chapter("Discussion", "discussion"),
        "conclusion": chapter("Conclusion", "conclusion"),
        "sheets": sheets, "prep": prep, "ctx": ctx, "lit_index": lit_index, "summary_facts": summary_facts,
    }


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
                "quality_log": e.get("quality_log") or [],
            }
            for e in experiments
        ]
        literature_path = find_latest_file(paths.CHAPTERS, topic, ".md")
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

    # Literatuurstudie splitsen in hoofdtekst + referenties: de hoofdtekst blijft
    # op zijn plek (na Introduction), de referenties gaan pas op het EINDE van
    # het document (zie save_thesis_chapters() en _split_literature_and_
    # references() hierboven) -- conform de officiële FEA-layout.
    literature_body, references_block = _split_literature_and_references(materials["literature_text"])

    structured = None
    try:
        structured = _write_structured_chapters(materials, literature_body, model=model)
    except Exception as e:  # noqa: BLE001 -- nooit de hele schrijfstap verliezen: terug naar de oude aanpak
        print(f"\nWAARSCHUWING: gestructureerd schrijven mislukt ({e}) -- terugval op één aanroep per hoofdstuk.")
    if structured:
        introduction, method, results = structured["introduction"], structured["method"], structured["results"]
        discussion, conclusion = structured["discussion"], structured["conclusion"]
    else:
        introduction = write_introduction_chapter(materials, model=model)
        method = write_method_chapter(materials, model=model)
        results = write_results_chapter(materials, model=model)
        discussion = write_discussion_chapter(materials, model=model)
        conclusion = write_conclusion_chapter(materials, model=model)
    reflection = write_reflection_chapter(materials, model=model)

    print(f"\nHoofdstukken (Introduction t/m Societal Reflection) duurden "
          f"{round(time.time() - start_time, 2)}s ({len(materials['experiments'])} experiment(en)).")

    # Abstract + Extended Abstract worden pas NU geschreven -- ze condenseren de
    # zonet geschreven hoofdstukken, dus mogen geen nieuwe claims introduceren.
    chapters_for_condensation = {
        "introduction": introduction, "method": method, "results": results,
        "discussion": discussion, "conclusion": conclusion,
    }
    abstract = write_abstract(materials, chapters_for_condensation, model=model)
    extended_abstract = write_extended_abstract(materials, chapters_for_condensation, model=model)
    abstract_checks = {}
    if structured:
        # Consistentie: de condensaties mogen niets beweren wat niet in de feiten staat (zie chapter_plans.py).
        abstract, abstract_checks["abstract"] = check_and_revise(
            "abstract", abstract, structured["summary_facts"], structured["ctx"], structured["lit_index"])
        # FEA: een zelfstandig leesbaar verkort artikel van ~1000-2000 woorden.
        extended_abstract, abstract_checks["extended_abstract"] = check_and_revise(
            "extended_abstract", extended_abstract, structured["summary_facts"], structured["ctx"],
            structured["lit_index"], min_words=1000)

    print(f"\nSchrijffase (alle hoofdstukken + abstract + extended abstract) duurde "
          f"{round(time.time() - start_time, 2)}s.")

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
        "abstract": abstract,
        "extended_abstract": extended_abstract,
        "introduction": introduction,
        # Letterlijk het al bestaande literatuurstudie-hoofdstuk (outputs/literature/chapters/),
        # ZONDER het referentieblok (dat gaat apart naar het einde) -- NIET
        # opnieuw laten schrijven. None als er geen literatuurstudie gevonden
        # werd voor dit onderwerp.
        "literature_review": literature_body,
        "references": references_block,
        "method": method,
        "results": results,
        "discussion": discussion,
        "conclusion": conclusion,
        "reflection": reflection,
        "programme": materials.get("programme"),
        "appendix_experiments": appendix_experiments,
        # Gestructureerd schrijven (27 okt 2026): feitenfiches, controles en hun resultaat, voor de evaluatie.
        "writing_mode": "structured" if structured else "single_call_fallback",
        "writing_models": ({"writer": model, "facts": FACTS_MODEL, "checks": CHECK_MODEL} if structured else {"writer": model}),
        "fact_sheets": structured["sheets"] if structured else None,
        "discussion_preparation": structured["prep"] if structured else None,
        "writing_checks": ({**summarize_log(structured["ctx"].log), "abstract_checks": abstract_checks}
                           if structured else None),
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


def _build_appendices_and_figures(chapters: dict, folder: str, safe_topic: str,
                                   timestamp: str) -> tuple[str, str, list[dict]]:
    """
    Bouwt de appendices (code + ruwe data, ÉÉN letterlijk stuk per experiment) en
    de figuur-Markdown voor Results -- puur Python-samenstelling, geen LLM-stap.
    Bij één experiment ziet dit er ongeveer uit zoals voorheen (Appendix A/B); bij
    meerdere wordt het Appendix A.1/B.1, A.2/B.2, enz., en meerdere figuren.
    Geeft (appendices_markdown, figures_markdown_to_append_after_results,
    figure_entries) terug -- figure_entries is de gestructureerde vorm
    ({"number", "caption"}) die _build_list_of_figures() nodig heeft.
    """
    exps = chapters.get("appendix_experiments") or []
    multi = len(exps) > 1

    appendix_parts = []
    figure_parts = []
    figure_entries = []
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
            figure_number = exp['index'] if multi else 1
            caption = (
                f"visualization generated by the experiment code itself "
                f"(see Appendix A{label}) as part of its output"
            )
            figure_parts.append(
                f"![Autonomously generated visualization of experiment {exp['index']}'s results]"
                f"({copied})\n\n*Figure {figure_number}: {caption}.*"
            )
            figure_entries.append({"number": figure_number, "caption": caption})

    return "\n\n".join(appendix_parts), "\n\n".join(figure_parts), figure_entries


def save_thesis_chapters(chapters: dict, folder: str = paths.THESIS) -> tuple[str, str]:
    """
    Bouwt het VOLLEDIGE, gelayoute document samen, in de volgorde van de
    officiële FEA-lay-out (zie FEA_LAYOUT_SOURCE hierboven, "PARTS OF THE
    MASTER'S DISSERTATION"), aangepast voor een autonoom gegenereerd
    demonstratie-document i.p.v. een echte Plato-indiening:

      Titelpagina + "About this document" -> Abstract -> Extended Abstract ->
      Contents -> List of Figures (indien aanwezig) -> List of Abbreviations
      (indien aanwezig) -> Chapter 1: Introduction -> Chapter 2: Literature
      Review -> Chapter 3: Method -> Chapter 4: Results -> Chapter 5:
      Discussion -> Chapter 6: Conclusion -> Chapter 7: Societal Reflection ->
      References -> Appendices.

    (Titelpagina, confidentialiteitsverklaring, voorwoord/dankwoord en de
    "toelating tot bruikleen"-verklaring uit de officiële lay-out zijn bewust
    vervangen door één eerlijke uitlegtekst -- zie _build_title_page(): dit is
    geen echte indiening met een individuele menselijke auteur, dus die
    onderdelen zouden anders verzonnen moeten worden zonder enige basis.)
    """
    os.makedirs(folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = _safe_topic(chapters["topic"])

    md_filename = f"{folder}/{safe_topic}_{timestamp}.md"

    literature_section = chapters.get("literature_review") or (
        "*(No literature review was available for this topic at the time these "
        "chapters were generated.)*"
    )
    references_section = chapters.get("references") or (
        "# References\n\n*(No literature review — and therefore no reference "
        "list — was available for this topic at the time this document was "
        "generated.)*"
    )

    appendices, figures_markdown, figure_entries = _build_appendices_and_figures(
        chapters, folder, safe_topic, timestamp
    )

    # Figuren: NA Results ingevoegd (niet door het model zelf geschreven -- het kent
    # het bestandspad niet -- maar hier programmatisch toegevoegd als ze bestaan).
    results_section = chapters["results"]
    if figures_markdown:
        results_section += f"\n\n{figures_markdown}"

    numbered_chapters = [
        _set_chapter_heading(chapters["introduction"], 1, CHAPTER_TITLES[0]),
        _set_chapter_heading(literature_section, 2, CHAPTER_TITLES[1]),
        _set_chapter_heading(chapters["method"], 3, CHAPTER_TITLES[2]),
        _set_chapter_heading(results_section, 4, CHAPTER_TITLES[3]),
        _set_chapter_heading(chapters["discussion"], 5, CHAPTER_TITLES[4]),
        _set_chapter_heading(chapters["conclusion"], 6, CHAPTER_TITLES[5]),
        _set_chapter_heading(chapters["reflection"], 7, CHAPTER_TITLES[6]),
    ]

    # Afkortingenlijst: optioneel, gescand over de genummerde hoofdtekst (dus NA
    # de hernummering, puur voor de leesbaarheid maakt dat geen verschil).
    abbreviations = extract_abbreviations("\n\n".join(numbered_chapters))
    list_of_abbreviations = _build_list_of_abbreviations(abbreviations)

    toc_titles = ["Abstract", "Extended Abstract"]
    if figure_entries:
        toc_titles.append("List of Figures")
    if list_of_abbreviations:
        toc_titles.append("List of Abbreviations and Symbols")
    toc_titles += [f"Chapter {i + 1}: {t}" for i, t in enumerate(CHAPTER_TITLES)]
    toc_titles += ["References"]
    if appendices:
        toc_titles.append("Appendices")

    front_matter = [
        _build_title_page(chapters),
        chapters["abstract"],
        chapters["extended_abstract"],
        _build_table_of_contents(toc_titles),
    ]
    if figure_entries:
        front_matter.append(_build_list_of_figures(figure_entries))
    if list_of_abbreviations:
        front_matter.append(list_of_abbreviations)

    sections = front_matter + numbered_chapters + [references_section]
    if appendices:
        # Expliciete "# Appendices"-koptekst zodat de inhoudstafel hierboven
        # (toc_titles) een geldige anchor heeft om naar te linken -- de losse
        # "# Appendix A/B..."-koppen daaronder zijn zelf geen geschikt doel.
        sections.append(f"# Appendices\n\n{appendices}")
    full_text = "\n\n".join(sections) + "\n"

    with open(md_filename, "w", encoding="utf-8") as f:
        f.write(full_text)

    json_filename = f"{folder}/{safe_topic}_{timestamp}.json"
    with open(json_filename, "w", encoding="utf-8") as f:
        json.dump(chapters, f, indent=2, ensure_ascii=False)

    print(f"\nThesishoofdstukken (leesbaar) opgeslagen in: {md_filename}")
    print(f"Volledige data + bronvermelding opgeslagen in: {json_filename}")

    # LaTeX-project (sinds 9 september 2026, studentenvraag: "ik wil de layout
    # eens zien in latex vorm... makkelijk in [Overleaf] kan importeren") --
    # puur een ANDERE opmaak van dezelfde, al gegenereerde inhoud, geen nieuwe
    # LLM-stap. Mag NOOIT de rest van deze functie laten crashen als er iets
    # misgaat (bv. een onverwachte markdown-constructie) -- de .md/.json
    # hierboven zijn dan nog steeds volwaardig opgeslagen.
    latex_zip_path = None
    try:
        from write_latex_project import build_latex_project, zip_latex_project
        # Ingekort onderwerp (27 okt 2026, gevonden door de dry run): het logo-pad in dit project werd anders
        # ~230-260 tekens, net op de Windows-grens (LongPathsEnabled staat standaard uit).
        latex_dir = f"{folder}/{safe_topic[:60]}_{timestamp}_latex"
        build_latex_project(chapters, latex_dir, copied_plot_dir=folder,
                             copied_plot_prefix=f"{safe_topic}_{timestamp}")
        latex_zip_path = zip_latex_project(latex_dir)
    except Exception as e:
        print(f"WAARSCHUWING: LaTeX-project kon niet gebouwd worden ({e}) -- "
              f"de .md/.json hierboven blijven wel gewoon beschikbaar.")

    return md_filename, json_filename, latex_zip_path


# ---------------------------------------------------------
# Test (achterwaarts-compatibel pad: leest het nieuwste enkelvoudige verslag in)
# ---------------------------------------------------------

if __name__ == "__main__":
    topic = sys.argv[1] if len(sys.argv) > 1 else "hallucination detection in large language models"

    chapters = write_thesis_chapters(topic)

    print("\n" + "=" * 80)
    print(chapters["abstract"])
    print("\n" + "=" * 80)
    print(chapters["extended_abstract"])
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
    print("\n" + "=" * 80)
    print(chapters["reflection"])

    save_thesis_chapters(chapters)
