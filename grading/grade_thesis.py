import os
import sys
import re
import json
import time
import glob
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

GRADING_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(GRADING_ROOT))
sys.path.insert(0, str(GRADING_ROOT.parent))

# Zie interpretation/interpret_results.py voor waarom dit nodig is: de Windows-
# console-encoding kan anders crashen op bepaalde Unicode-tekens in AI-tekst.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from rubric import RUBRIC, VALID_LEVELS, APPLICABLE_KEYS, NOT_APPLICABLE_KEYS  # noqa: E402
from llm_providers import get_client_and_model  # noqa: E402
import paths  # noqa: E402

load_dotenv()

# Zie llm_providers.py: welke provider/model de "grading"-stap gebruikt, staat
# daar centraal ingesteld -- hier enkel opvragen, niet meer zelf een client
# aanmaken met een hardcoded "gpt-4o".
client, MODEL = get_client_and_model("grading")

# ---------------------------------------------------------
# LAATSTE agent van de architectuur: beoordeelt de VOLLEDIGE gegenereerde
# thesis tegen de officiële UGent-rubric (zie rubric.py). Dit beoordeelt het
# eindproduct van het systeem zelf -- niet de eigen masterproef van de student
# over dit systeem.
# ---------------------------------------------------------
# Grondingsprincipe, zelfde als overal elders in dit project: GEEN score
# verzinnen waar geen basis voor is. Twee concrete gevolgen:
# 1. De 4 criteria die het gedrag van een MENSELIJKE student over tijd
#    beoordelen (deadlines, attitude, feedback verwerken, zelfreflectie over
#    persoonlijke groei) worden NOOIT gescoord -- rubric.py markeert ze als
#    "applicable": False, en de agent wordt dat expliciet verboden te
#    overschrijven.
# 2. Er wordt GEEN enkel numeriek eindcijfer berekend. De officiële rubric zelf
#    definieert geen formule om de 16 beoordeelbare niveaus te combineren tot
#    één cijfer (dat is een examinator-beslissing) -- een AI die zelf een
#    percentage verzint zou precisie claimen die het brondocument niet geeft.


def _format_rubric_for_prompt() -> str:
    """Zet rubric.py om in leesbare tekst voor de systeemprompt -- enkel de
    16 TOEPASBARE criteria; de 4 niet-toepasbare worden apart, expliciet
    vermeld zodat het model weet dat ze bestaan maar bewust niet gevraagd
    worden."""
    blocks = []
    current_group = None
    for c in RUBRIC:
        if not c["applicable"]:
            continue
        if c["group"] != current_group:
            current_group = c["group"]
            blocks.append(f"\n## {current_group}")
        block = [f"\n### {c['criterion']} (key: \"{c['key']}\")"]
        if c.get("note_for_ai_context"):
            block.append(f"(Context voor jou als beoordelaar: {c['note_for_ai_context']})")
        for level in VALID_LEVELS:
            block.append(f"- {level}: {c['levels'][level]}")
        blocks.append("\n".join(block))
    return "\n".join(blocks)


def _format_na_criteria_for_prompt() -> str:
    lines = []
    for c in RUBRIC:
        if c["applicable"]:
            continue
        lines.append(f"- {c['criterion']} (key: \"{c['key']}\"): {c['na_reason']}")
    return "\n".join(lines)


GRADING_SYSTEM_PROMPT = f"""Je bent een onafhankelijke examinator die een AUTONOOM
GEGENEREERDE masterproef-thesis beoordeelt tegen de officiële UGent-rubric voor
ingenieurswetenschappen. Deze thesis werd door een AI-onderzoekssysteem volledig
zelfstandig geschreven (literatuurstudie, hypothese, methodologie, experiment,
resultaten, discussie, conclusie) -- er is GEEN menselijke student die dit
proces doorliep.

Je krijgt het VOLLEDIGE, samengevoegde thesisdocument (inclusief de appendices met
de effectief uitgevoerde code en de ruwe resultaten), plus wat procesmetadata
(aantal validatie-/kwaliteitsrondes, of de uitvoering slaagde).

BEOORDEEL de volgende {len(APPLICABLE_KEYS)} criteria, ELK individueel, tegen
PRECIES de 4 niveaus zoals hieronder letterlijk gegeven (dit is de officiële
rubric-tekst, verzin GEEN eigen omschrijvingen):
{_format_rubric_for_prompt()}

DE VOLGENDE {len(NOT_APPLICABLE_KEYS)} CRITERIA MAG JE NIET SCOREN -- ze beoordelen
het gedrag van een MENSELIJKE student over de duur van een project (deadlines,
motivatie, hoe die op mentor-feedback reageert), en dat is voor een autonoom
gegenereerd document niet zinvol te beoordelen. Neem ze WEL op in je antwoord,
met "applicable": false en de gegeven reden (herformuleer die gerust, maar
verzin GEEN score):
{_format_na_criteria_for_prompt()}

BELANGRIJKE REGELS:
- Baseer elke beoordeling op CONCREET bewijs uit het gegeven document (citeer of
  parafraseer specifiek wat je zag). Geen vage, algemene uitspraken.
- Als een verwacht onderdeel volledig ONTBREEKT (bv. geen reflectie-hoofdstuk
  over duurzaamheid/ethiek/internationale context), zeg dat dan EXPLICIET en
  beoordeel dat criterium eerlijk als "Insufficient or Weak" met als reden het
  ontbrekende onderdeel -- verzin geen inhoud die er niet is om een hoger niveau
  te kunnen toekennen.
- Wees kritisch en eerlijk, geen automatische hoge scores. Twijfel je tussen
  twee niveaus, kies dan het LAGERE en leg uit waarom.
- Bereken GEEN totaalcijfer, percentage, of gewogen gemiddelde -- de officiële
  rubric definieert daar zelf geen formule voor. Geef enkel een kwalitatieve
  "overall_summary" (een paar zinnen: waar staat dit werk sterk, waar zwak).
- "notable_gaps": expliciete lijst van volledig ontbrekende onderdelen die de
  rubric wel verwacht (bv. een reflectie-hoofdstuk), apart van de gewone
  per-criterium beoordelingen.

KALIBRATIE — DIT IS BELANGRIJK, lees dit aandachtig:
- "Excellent" moet ZELDZAAM zijn: enkel toekennen bij werk dat op dat specifieke
  punt écht uitzonderlijk is, niet gewoon "deed wat verwacht werd zonder problemen".
- "Good or Very Good" vereist een SPECIFIEKE, aantoonbare sterkte die je letterlijk
  kan citeren -- niet enkel "geen duidelijke fout gezien". Bij twijfel: "Sufficient".
- CONSISTENTIE-CHECK, verplicht: als je ergens een feit (bv. "viel terug op
  synthetische/gesimuleerde data", "had meerdere pogingen nodig", "een onderdeel
  van de specificatie werd vereenvoudigd") gebruikt als reden om een criterium
  LAAG te beoordelen, mag datZELFDE feit NERGENS anders herkaderd worden als een
  sterk punt (bv. als "flexibiliteit" of "efficiëntie"). Eén onderliggend feit
  krijgt in je hele beoordeling een consistente lezing.
- MEER kwaliteits-/revisierondes nodig hebben is GEEN teken van efficiëntie of
  goede organisatie — het is het tegenovergestelde: het betekent dat een eerdere
  poging niet voldeed. Enkel een LAAG aantal rondes (0, of hooguit 1) mag als
  positief signaal voor "Organizational skills and application" gelden.

Antwoord UITSLUITEND met geldige JSON, zonder extra tekst of markdown-codeblok,
in dit exacte formaat:
{{
  "applicable_criteria": {{
    "<key>": {{"level": "Excellent" of "Good or Very Good" of "Sufficient" of "Insufficient or Weak", "justification": "..."}},
    ...  (voor elk van de {len(APPLICABLE_KEYS)} toepasbare criteria)
  }},
  "not_applicable_criteria": {{
    "<key>": {{"reason": "..."}},
    ...  (voor elk van de {len(NOT_APPLICABLE_KEYS)} niet-toepasbare criteria)
  }},
  "notable_gaps": ["...", "..."],
  "overall_summary": "..."
}}
"""


CRITIQUE_SYSTEM_PROMPT = """Je bent een STRENGE tweede lezer die een collega-
examinator's beoordeling van een masterproef-thesis controleert op precies twee
soorten fouten, VOOR die beoordeling definitief wordt:

1. INCONSISTENTIE: is er een onderliggend feit (bv. "viel terug op synthetische
   data", "meerdere pogingen nodig", "een deel van de specificatie werd
   vereenvoudigd") dat bij het ene criterium als reden voor een LAGE beoordeling
   dient, maar bij een ander criterium herkaderd wordt als een STERK punt (bv.
   "flexibiliteit", "efficiëntie", "goede aanpassing")? Dat mag niet -- kies één
   consistente lezing en verlaag het te lief beoordeelde criterium.
2. ONGEGRONDE MILDHEID: staat er een "Excellent" of "Good or Very Good" waarvoor
   de gegeven onderbouwing eigenlijk vaag is, of enkel zegt "deed wat verwacht
   werd" zonder een SPECIFIEK, aantoonbaar sterk punt? Verlaag die dan naar
   "Sufficient" (of lager, als de onderbouwing dat rechtvaardigt).

Je krijgt de eerste beoordeling (alle criteria + onderbouwing) en het originele
thesisdocument ter referentie. Geef een HERZIENE versie terug in HETZELFDE
JSON-formaat als de eerste beoordeling. Verander een niveau ENKEL als je een
concrete inconsistentie of ongegronde mildheid vond -- niet zomaar overal
verlagen. Voeg een extra veld "revision_notes" toe: een lijst van korte zinnen
die uitleggen welke criteria je aanpaste en waarom (leeg als er niets aangepast
werd)."""


def _critique_and_revise_grading(thesis_text: str, initial_grading: dict,
                                  model: str = MODEL, max_retries: int = 2) -> dict:
    user_prompt = f"""EERSTE BEOORDELING (te controleren):
{json.dumps(initial_grading, ensure_ascii=False, indent=2)}

ORIGINEEL THESISDOCUMENT (ter referentie):
{thesis_text}

Controleer de eerste beoordeling volgens de instructies uit de systeemprompt en
geef de (eventueel herziene) versie terug."""

    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                max_tokens=5000 + attempt * 2000,  # DeepSeek is breedspraakiger in JSON dan GPT-4o (empirisch, 22 sep)
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": CRITIQUE_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
            )
            revised = json.loads(response.choices[0].message.content)

            missing_applicable = [k for k in APPLICABLE_KEYS if k not in revised.get("applicable_criteria", {})]
            missing_na = [k for k in NOT_APPLICABLE_KEYS if k not in revised.get("not_applicable_criteria", {})]
            if missing_applicable or missing_na:
                raise ValueError(f"Ontbrekende criteria in herziene beoordeling: {missing_applicable + missing_na}")
            for key, entry in revised["applicable_criteria"].items():
                if entry.get("level") not in VALID_LEVELS:
                    raise ValueError(f"Onverwacht niveau voor '{key}': {entry.get('level')!r}")

            revised.setdefault("revision_notes", [])
            return revised
        except Exception as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"Controle-pas poging {attempt + 1} mislukt ({e}), probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                # De controle-pas is een verbetering, geen harde vereiste -- als ze
                # zelf na alle pogingen faalt, geef dan gewoon de eerste (nog
                # ongecontroleerde) beoordeling terug in plaats van de hele
                # beoordelingsstap te laten crashen.
                print(f"Controle-pas definitief mislukt ({e}), eerste beoordeling wordt zonder controle gebruikt.")
                initial_grading.setdefault("revision_notes", [])
                return initial_grading


def _design_rounds_annotation(design_rounds) -> str:
    if design_rounds == 0:
        return " -- LAAG, positief signaal."
    if isinstance(design_rounds, int) and design_rounds > 0:
        return " -- er was minstens 1 herziening nodig vooraleer de methodologie voldeed."
    return ""


def _quality_rounds_annotation(quality_rounds) -> str:
    if quality_rounds == 0:
        return " -- LAAG, positief signaal: de eerste poging was al voldoende trouw aan de specificatie."
    if isinstance(quality_rounds, int) and quality_rounds > 0:
        return (
            f" -- LET OP: dit betekent dat {quality_rounds} eerdere poging(en) NIET voldoende trouw waren aan "
            f"de specificatie en herdaan moesten worden. Dit is een aanwijzing van MOEITE om de methodologie "
            f"correct uit te voeren, GEEN teken van efficiëntie of goede organisatie, ongeacht of de "
            f"uiteindelijke poging wel slaagde."
        )
    return ""


def _load_process_context(topic: str) -> str:
    """Laadt lichte procesmetadata (kwaliteitsrondes, validatierondes, aantal
    deelexperimenten) uit het meest recente outputs/runs/-verslag voor dit
    onderwerp -- gebruikt als bewijsmateriaal voor "Organizational skills and
    application" en "Implementation". Geeft een uitleg-tekst terug i.p.v. te
    falen als er geen pipeline-verslag gevonden wordt.

    Sinds het onderzoeksprogramma (8 september 2026) draait elk deelexperiment
    onder een EIGEN voorvoegsel ("experiment_<i>_design"/"..._quality_loop") --
    dit leest die per-deelexperiment structuur uit, met een fallback naar de
    oudere, vlakke structuur ("experiment_design" + top-level
    "quality_rounds_needed") voor pipeline-verslagen van vóór die verandering."""
    safe_topic = topic.replace(" ", "_").replace("/", "_")
    files = glob.glob(os.path.join(paths.RUNS, f"{safe_topic}_*.json"))
    if not files:
        return "(geen pipeline-procesverslag beschikbaar voor dit onderwerp)"

    latest = max(files, key=os.path.getmtime)
    with open(latest, encoding="utf-8") as f:
        run_report = json.load(f)

    stages = run_report.get("stages", {})
    experiments_succeeded = run_report.get("experiments_succeeded")
    experiments_planned = run_report.get("experiments_planned")

    design_stage_keys = sorted(
        (k for k in stages if re.fullmatch(r"experiment_\d+_design", k)),
        key=lambda k: int(k.split("_")[1]),
    )

    if design_stage_keys:
        lines = []
        if experiments_planned is not None:
            mismatch = (isinstance(experiments_succeeded, int) and isinstance(experiments_planned, int)
                        and experiments_succeeded < experiments_planned)
            lines.append(
                f"Onderzoeksprogramma: {experiments_succeeded}/{experiments_planned} deelexperiment(en) "
                f"leverden een bruikbaar resultaat op."
                + (" LET OP: niet elk gepland deelexperiment slaagde." if mismatch else "")
            )
            # Adaptief programma (sinds 26 okt 2026): minder experimenten dan het maximum is een bewuste,
            # gemotiveerde keuze van de onderzoeksdirecteur, GEEN tekortkoming op zich.
            decisions = run_report.get("director_decisions") or []
            if run_report.get("experiments_max"):
                lines.append(f"Adaptief programma: {experiments_planned} van maximaal {run_report['experiments_max']} "
                             f"experiment(en) uitgevoerd. Beslissingen: "
                             + ("; ".join(f"na experiment {d.get('after_experiment')}: {d.get('decision')} "
                                          f"({d.get('rationale', '')[:200]})" for d in decisions) or "geen"))
        for design_key in design_stage_keys:
            i = design_key.split("_")[1]
            design_stage = stages.get(design_key, {})
            quality_stage = stages.get(f"experiment_{i}_quality_loop", {})
            design_rounds = design_stage.get("rounds_needed")
            quality_rounds = quality_stage.get("rounds_needed")
            lines.append(f"\nDeelexperiment {i}:")
            lines.append(
                f"  Ontwerp-/validatierondes nodig: {design_rounds if design_rounds is not None else '(onbekend)'}"
                + _design_rounds_annotation(design_rounds)
            )
            lines.append(f"  Ontwerp in één keer volledig goedgekeurd: {design_stage.get('fully_approved', '(onbekend)')}")
            lines.append(
                f"  Kwaliteitsrondes nodig (uitvoering+interpretatie samen): "
                f"{quality_rounds if quality_rounds is not None else '(onbekend)'}"
                + _quality_rounds_annotation(quality_rounds)
            )
        return "\n".join(lines)

    # Fallback: pipeline-verslag van vóór het onderzoeksprogramma (één, vlak
    # experiment i.p.v. een programma van deelexperimenten).
    design_stage = stages.get("experiment_design", {})
    design_rounds = design_stage.get("rounds_needed")
    quality_rounds = run_report.get("quality_rounds_needed")

    lines = [
        f"Aantal ontwerp-/validatierondes nodig: {design_rounds if design_rounds is not None else '(onbekend)'}"
        + _design_rounds_annotation(design_rounds),
        f"Ontwerp in één keer volledig goedgekeurd: {design_stage.get('fully_approved', '(onbekend)')}",
        f"Aantal kwaliteitsrondes nodig (uitvoering+interpretatie samen): "
        f"{quality_rounds if quality_rounds is not None else '(onbekend)'}"
        + _quality_rounds_annotation(quality_rounds),
    ]
    return "\n".join(lines)


def _generate_initial_grading(topic: str, thesis_text: str, process_context: str,
                               model: str = MODEL, max_retries: int = 2) -> dict:
    user_prompt = f"""ONDERWERP: {topic}

PROCESMETADATA (bewijsmateriaal voor "Organizational skills and application"
en "Implementation"):
{process_context}

VOLLEDIG GEGENEREERD THESISDOCUMENT (Introduction t/m Conclusion + appendices):
{thesis_text}

Beoordeel dit document volgens de instructies uit de systeemprompt."""

    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                max_tokens=5000 + attempt * 2000,  # DeepSeek is breedspraakiger in JSON dan GPT-4o (empirisch, 22 sep)
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": GRADING_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
            )
            grading = json.loads(response.choices[0].message.content)

            missing_applicable = [k for k in APPLICABLE_KEYS if k not in grading.get("applicable_criteria", {})]
            missing_na = [k for k in NOT_APPLICABLE_KEYS if k not in grading.get("not_applicable_criteria", {})]
            if missing_applicable or missing_na:
                raise ValueError(f"Ontbrekende criteria in beoordeling: {missing_applicable + missing_na}")

            for key, entry in grading["applicable_criteria"].items():
                if entry.get("level") not in VALID_LEVELS:
                    raise ValueError(f"Onverwacht niveau voor '{key}': {entry.get('level')!r}")

            return grading
        except Exception as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"Beoordeling poging {attempt + 1} mislukt ({e}), probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                raise RuntimeError(f"Kon geen geldige beoordeling genereren na {max_retries + 1} pogingen: {e}")


GRADING_CODE_CHARS = 6000
GRADING_DATA_CHARS = 5000


def text_for_grading(thesis_text: str) -> str:
    """De hoofdtekst volledig, de appendices ingekort (27 okt 2026): met 3 experimenten was het document
    ~154k tokens, over de context van het beoordelingsmodel. De beoordelaar kan de implementatie nog altijd
    inzien (begin en einde van de code, de samenvattende output-velden), maar niet elke per-seed-lijst."""
    sys.path.insert(0, str(GRADING_ROOT.parent / "thesis_writing"))
    from llm_text import compact_code, compact_output

    marker = "\n# Appendices"
    idx = thesis_text.find(marker)
    if idx == -1:
        return thesis_text
    body, appendix = thesis_text[:idx], thesis_text[idx:]

    def shorten(m: re.Match) -> str:
        lang, content = m.group(1), m.group(2)
        if lang == "python":
            return f"```python\n{compact_code(content, GRADING_CODE_CHARS)}\n```"
        try:
            return f"```json\n{compact_output(json.loads(content), GRADING_DATA_CHARS)}\n```"
        except json.JSONDecodeError:
            return f"```{lang}\n{content[:GRADING_DATA_CHARS]}\n```"

    appendix = re.sub(r"```(\w*)\n(.*?)\n```", shorten, appendix, flags=re.S)
    note = ("\n\n*(For grading, the code and raw data in the appendices below are shortened; the full versions "
            "are in the generated document.)*\n")
    return body + marker + note + appendix[len(marker):]


def grade_thesis(topic: str, thesis_text: str, model: str = MODEL, max_retries: int = 2) -> dict:
    """
    Twee passen, zelfde grondprincipe als de tweepas-aanpak elders in dit project
    (bv. generate_chapter.py, check_hallucination()): een aparte, gefocuste
    controle-stap achteraf werkt betrouwbaarder dan proberen alles in 1 prompt
    foutloos te krijgen. Pas 1 beoordeelt; pas 2 controleert specifiek op
    inconsistentie (hetzelfde feit elders als sterk punt herkaderd) en ongegronde
    mildheid, en verlaagt waar nodig.
    """
    process_context = _load_process_context(topic)
    thesis_text = text_for_grading(thesis_text)

    print("  Eerste beoordeling opstellen...")
    initial_grading = _generate_initial_grading(topic, thesis_text, process_context, model=model,
                                                 max_retries=max_retries)

    print("  Controle-pas: checken op inconsistentie/ongegronde mildheid...")
    return _critique_and_revise_grading(thesis_text, initial_grading, model=model, max_retries=max_retries)


# ---------------------------------------------------------
# Leesbare Markdown-weergave (voor het "mooie mapje" met eindresultaten --
# zie run_pipeline.py, _build_final_package())
# ---------------------------------------------------------

def render_grading_markdown(topic: str, grading: dict) -> str:
    rubric_by_key = {c["key"]: c for c in RUBRIC}
    lines = [f"# Grading Report — {topic}", ""]
    lines.append(
        "*Assessed by an AI agent against the official UGent rubric for the "
        "master's dissertation (Faculty of Engineering and Architecture). "
        "This assesses the autonomously generated document itself — see the "
        "\"Not applicable\" section below for criteria that assess human "
        "conduct and could not be judged from the document alone.*"
    )
    lines.append("")
    lines.append("## Summary")
    lines.append("")
    lines.append(grading["overall_summary"])

    if grading.get("revision_notes"):
        lines.append("")
        lines.append(
            "*A second, independent pass reviewed this assessment for inconsistency "
            "(the same underlying fact framed as a weakness in one criterion and a "
            "strength in another) and unwarranted leniency, and adjusted the "
            "following:*"
        )
        for note in grading["revision_notes"]:
            lines.append(f"- {note}")

    if grading.get("notable_gaps"):
        lines.append("")
        lines.append("## Notable Gaps")
        lines.append("")
        for gap in grading["notable_gaps"]:
            lines.append(f"- {gap}")

    lines.append("")
    lines.append("## Assessed Criteria")

    current_group = None
    for c in RUBRIC:
        if not c["applicable"] or c["key"] not in grading["applicable_criteria"]:
            continue
        if c["group"] != current_group:
            current_group = c["group"]
            lines.append("")
            lines.append(f"*{current_group}*")
        entry = grading["applicable_criteria"][c["key"]]
        lines.append("")
        lines.append(f"### {c['criterion']} — **{entry['level']}**")
        lines.append("")
        lines.append(entry["justification"])

    lines.append("")
    lines.append("## Not Applicable")
    lines.append("")
    lines.append(
        "The following criteria assess a *human* student's conduct over the "
        "course of a multi-month project (deadlines, motivation, how they "
        "respond to supervisor feedback). There is no comparable process to "
        "observe for a document produced by a single autonomous pipeline run, "
        "so these are intentionally left unscored rather than assigning a "
        "level with no basis."
    )
    for c in RUBRIC:
        if c["applicable"] or c["key"] not in grading["not_applicable_criteria"]:
            continue
        entry = grading["not_applicable_criteria"][c["key"]]
        lines.append("")
        lines.append(f"### {c['criterion']}")
        lines.append("")
        lines.append(entry["reason"])

    return "\n".join(lines) + "\n"


# ---------------------------------------------------------
# Opslaan + weergeven
# ---------------------------------------------------------

def save_grading_report(topic: str, grading: dict, folder: str = paths.GRADING) -> str:
    os.makedirs(folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = topic.replace(" ", "_").replace("/", "_")
    filename = f"{folder}/{safe_topic}_{timestamp}.json"

    output = {
        "topic": topic,
        "generated_at": datetime.now().isoformat(),
        "grading": grading,
    }

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    print(f"\nBeoordeling opgeslagen in: {filename}")
    return filename


def print_grading_summary(grading: dict):
    rubric_by_key = {c["key"]: c for c in RUBRIC}

    print("Beoordeelde criteria:")
    for key, entry in grading["applicable_criteria"].items():
        criterion = rubric_by_key[key]["criterion"] if key in rubric_by_key else key
        print(f"  - {criterion}: {entry['level']}")
        print(f"      {entry['justification']}")

    print("\nNiet-toepasbaar (gedrag van een menselijke student, niet beoordeelbaar):")
    for key, entry in grading["not_applicable_criteria"].items():
        criterion = rubric_by_key[key]["criterion"] if key in rubric_by_key else key
        print(f"  - {criterion}: {entry['reason']}")

    if grading.get("notable_gaps"):
        print("\nOntbrekende onderdelen:")
        for gap in grading["notable_gaps"]:
            print(f"  - {gap}")

    if grading.get("revision_notes"):
        print("\nAangepast door de controle-pas:")
        for note in grading["revision_notes"]:
            print(f"  - {note}")

    print(f"\nAlgemene samenvatting:\n  {grading['overall_summary']}")


# ---------------------------------------------------------
# Test: meest recente gegenereerde thesis beoordelen
# ---------------------------------------------------------

def find_latest_thesis(topic: str, folder: str = paths.THESIS) -> str:
    safe_topic = topic.replace(" ", "_").replace("/", "_")
    files = glob.glob(os.path.join(folder, f"{safe_topic}_*.md"))
    if not files:
        raise FileNotFoundError(
            f"Geen gegenereerde thesis gevonden voor '{topic}' in '{folder}'. "
            f"Draai eerst run_pipeline.py of write_thesis_chapters.py."
        )
    return max(files, key=os.path.getmtime)


if __name__ == "__main__":
    topic = sys.argv[1] if len(sys.argv) > 1 else "graph coloring algorithm optimization"

    thesis_path = find_latest_thesis(topic)
    print(f"Thesisdocument inladen uit: {thesis_path}")
    with open(thesis_path, encoding="utf-8") as f:
        thesis_text = f.read()

    print(f"Beoordelen ({len(thesis_text.split())} woorden)...")
    grading = grade_thesis(topic, thesis_text)

    print("\n" + "=" * 80)
    print_grading_summary(grading)

    save_grading_report(topic, grading)
