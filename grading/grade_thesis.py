import os
import sys
import json
import time
import glob
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv
from openai import OpenAI

GRADING_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(GRADING_ROOT))

# Zie interpretation/interpret_results.py voor waarom dit nodig is: de Windows-
# console-encoding kan anders crashen op bepaalde Unicode-tekens in AI-tekst.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from rubric import RUBRIC, VALID_LEVELS, APPLICABLE_KEYS, NOT_APPLICABLE_KEYS  # noqa: E402

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODEL = "gpt-4o"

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


def _load_process_context(topic: str) -> str:
    """Laadt lichte procesmetadata (kwaliteitsrondes, validatierondes, aantal
    pogingen) uit het meest recente pipeline_runs/-verslag voor dit onderwerp --
    gebruikt als bewijsmateriaal voor "Organizational skills and application"
    en "Implementation". Optioneel: geeft "(niet beschikbaar)" terug als er
    geen pipeline-verslag gevonden wordt, i.p.v. te falen."""
    safe_topic = topic.replace(" ", "_").replace("/", "_")
    files = glob.glob(os.path.join("pipeline_runs", f"{safe_topic}_*.json"))
    if not files:
        return "(geen pipeline-procesverslag beschikbaar voor dit onderwerp)"

    latest = max(files, key=os.path.getmtime)
    with open(latest, encoding="utf-8") as f:
        run_report = json.load(f)

    design_stage = run_report.get("stages", {}).get("experiment_design", {})
    lines = [
        f"Aantal ontwerp-/validatierondes nodig: {design_stage.get('rounds_needed', '(onbekend)')}",
        f"Ontwerp in één keer volledig goedgekeurd: {design_stage.get('fully_approved', '(onbekend)')}",
        f"Aantal kwaliteitsrondes nodig (uitvoering+interpretatie samen): "
        f"{run_report.get('quality_rounds_needed', '(onbekend)')}",
    ]
    return "\n".join(lines)


def grade_thesis(topic: str, thesis_text: str, model: str = MODEL, max_retries: int = 2) -> dict:
    process_context = _load_process_context(topic)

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
                max_tokens=4000,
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

def save_grading_report(topic: str, grading: dict, folder: str = "grading/output") -> str:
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

    print(f"\nAlgemene samenvatting:\n  {grading['overall_summary']}")


# ---------------------------------------------------------
# Test: meest recente gegenereerde thesis beoordelen
# ---------------------------------------------------------

def find_latest_thesis(topic: str, folder: str = "thesis_writing/output") -> str:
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
