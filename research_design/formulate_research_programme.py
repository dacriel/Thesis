import os
import sys
import json
import time
from datetime import datetime
from dotenv import load_dotenv

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from llm_providers import get_client_and_model  # noqa: E402
from formulate_hypothesis import load_literature_text  # hergebruikt, zelfde bronlogica

load_dotenv()

# Zie llm_providers.py: welke provider/model de "research_programme"-stap
# gebruikt, staat daar centraal ingesteld.
client, MODEL = get_client_and_model("research_programme")

# ---------------------------------------------------------
# STAP 0 (uitgebreid): i.p.v. ÉÉN hypothese, een klein ONDERZOEKSPROGRAMMA --
# één overkoepelende onderzoeksvraag, uitgewerkt in N SAMENHANGENDE
# deelhypotheses die elk een ANDER facet van diezelfde vraag onderzoeken.
# ---------------------------------------------------------
# Waarom dit bestaat (i.p.v. gewoon N keer formulate_hypothesis() aanroepen):
# losse, onafhankelijke aanroepen zouden N ONGERELATEERDE hypotheses kunnen
# opleveren die toevallig hetzelfde brede onderwerp delen -- dan wordt de
# uiteindelijke thesis N losse, niet-verbonden mini-experimenten i.p.v. één
# samenhangend onderzoek. Door alle deelhypotheses in ÉÉN aanroep te laten
# ontstaan, kan het model ze bewust op elkaar afstemmen (bv. dezelfde aanpak
# op een andere schaal/conditie/metriek testen), en moet het expliciet
# verantwoorden hoe elke deelhypothese zich tot de andere verhoudt --
# dat verband wordt later letterlijk hergebruikt in Introduction/Discussion
# (zie thesis_writing/write_thesis_chapters.py) om de samenhang te bewaken.
#
# VRIJHEID IN VORM (toegevoegd 8 september 2026, na expliciete feedback van de
# student: "het hoeven niet per se aparte experimenten te zijn, het kan ook een
# groter experiment zijn... anders gaat alles dezelfde vorm aannemen"):
# "max_hypotheses" is een BOVENGRENS, geen verplicht aantal. Het model kiest
# zelf hoeveel deelhypotheses het formuleert (1 tot max_hypotheses) op basis
# van wat het onderwerp ECHT vraagt. Eén enkele, rijkere deelhypothese die via
# één groter, meer-conditie experiment getoetst wordt (zie de "RIJKDOM"-eis in
# design_experiment.py -- meerdere condities/schaalgroottes/trials binnen ÉÉN
# experiment) is een even geldige uitkomst als 3 apart uitgevoerde
# deelexperimenten. Dit voorkomt dat elke thesis er kunstmatig hetzelfde uitziet
# ongeacht onderwerp/hypothese.

PROGRAMME_SYSTEM_PROMPT = """Je bent een onderzoeksmethodoloog die een onderzoeks-
programma opzet rond een breed CS-onderzoeksonderwerp: één overkoepelende
onderzoeksvraag, uitgewerkt in deelhypotheses.

BELANGRIJK — VRIJHEID IN VORM: jij bepaalt zelf HOEVEEL deelhypotheses hier nodig
zijn, van 1 tot maximaal {max_hypotheses}. Er is GEEN verplicht aantal, en meer is
NIET automatisch beter. Kies wat het onderwerp en de overkoepelende vraag echt
vereisen:
- Leent de vraag zich tot één enkele, maar dan wel RIJKERE hypothese — bv. een
  methode systematisch getoetst over meerdere condities/schaalgroottes/varianten
  binnen één groter experiment — formuleer dan gewoon 1 hypothese. Dat is een
  volwaardig, vaak zelfs sterker programma dan kunstmatig opsplitsen in meerdere
  losse deelhypotheses enkel om een aantal te halen.
- Zijn er ECHT meerdere, apart te ontwerpen/uit te voeren invalshoeken nodig om de
  overkoepelende vraag te beantwoorden (bv. twee wezenlijk verschillende methodes
  die elk hun eigen experiment vergen, of dezelfde claim op duidelijk gescheiden
  deelaspecten), formuleer dan meerdere deelhypotheses (tot het maximum).
- Splits NOOIT enkel op om aan een getal te komen. Als het onderwerp het niet
  natuurlijk vraagt, is 1 (goed uitgewerkte) hypothese beter dan 2 of 3
  kunstmatig uit elkaar getrokken varianten.

ALS je WEL voor meerdere deelhypotheses kiest, geldt: dit is GEEN verzameling van
LOSSE, ONGERELATEERDE experimenten die toevallig hetzelfde onderwerp delen. De
deelhypotheses moeten dan expliciet met elkaar te maken hebben, zodat een latere
discussie ze zinvol kan vergelijken en verbinden. Denk aan patronen zoals:
- dezelfde aanpak/methode testen op verschillende schaalgroottes, condities, of
  datasets, om te zien of een effect standhoudt;
- dezelfde onderzoeksvraag benaderen met verschillende, concurrerende methodes;
- een aanpak testen op verschillende deelaspecten van hetzelfde probleem (bv.
  snelheid ÉN nauwkeurigheid, of twee verschillende componenten van eenzelfde
  systeem);
- een hoofdbevinding uit de literatuur op één front bevestigen, en op een
  aanpalend front nuanceren/uitdagen.

Je krijgt het brede onderzoeksonderwerp en, indien beschikbaar, de bijhorende
literatuurstudie.

Voor elke deelhypothese gelden dezelfde eisen als voor een losse hypothese:
- Een SPECIFIEKE, falsifieerbare bewering, geen vage onderzoeksvraag.
- OPERATIONALISEERBAAR: noem de te meten grootheid (metriek) en de vergelijking, zodat
  duidelijk is wat als bevestiging of verwerping telt, niet enkel "X verbetert Y".
- Toetsbaar op CPU-schaal: het beweerde effect moet ook bij een realistisch op CPU
  uitvoerbaar experiment kunnen optreden en meetbaar zijn (een effect dat pas bij zeer
  grote modellen of datasets verschijnt is hier NIET toetsbaar).
- Beperkt genoeg om binnen een volledig geautomatiseerd experiment
  getoetst te kunnen worden: haalbaar op een gewone CPU-machine (2 kernen, geen
  GPU, geen vaste tijdslimiet), geen mens, geen fysieke hardware. Gaat het onderwerp over hardware
  (microcontroller, edge-GPU, telefoon)? Formuleer de hypothese dan over MEETBARE
  proxies zoals modelgrootte, aantal parameters, MACs/FLOPs of CPU-latency, niet
  over een echt toestel of echte energiemeting: die zijn hier niet te meten.
- Waar mogelijk EXPLICIET gegrond in een concrete bevinding uit de
  literatuurstudie (met "Citeer als"-verwijzing) — niet elke deelhypothese hoeft
  dit, maar minstens één zou het moeten zijn als er literatuur beschikbaar is.

BELANGRIJKE REGELS:
- Verzin GEEN specifieke bevindingen, cijfers, of paper-namen uit de literatuur
  die niet letterlijk in de gegeven tekst staan.
- "relation_to_other_hypotheses": bij MEER dan 1 deelhypothese is dit VERPLICHT
  en moet CONCREET zijn: leg exact uit hoe deze deelhypothese zich verhoudt tot
  de andere (bv. "test dezelfde optimalisatie als hypothese 1, maar nu op de
  nauwkeurigheid i.p.v. de snelheid"). "Ze gaan allebei over onderwerp X" is
  NIET voldoende. Kies je voor precies 1 hypothese, vul dit veld dan in met
  "n.v.t. — dit programma bestaat uit één (rijkere) hypothese" of vergelijkbaar.
- "programme_rationale" legt uit waarom dit specifieke aantal en deze
  deelhypothese(s) SAMEN een zinvol, coherent geheel vormen dat de
  overkoepelende vraag dekt — inclusief, bij 1 hypothese, waarom 1 hypothese
  hier volstaat/beter past dan opsplitsen.

Antwoord UITSLUITEND met geldige JSON, zonder extra tekst of markdown-codeblok,
in dit exacte formaat:
{{
  "topic": "...",
  "overarching_question": "...",
  "programme_rationale": "...",
  "hypotheses": [
    {{
      "hypothesis": "...",
      "rationale_for_hypothesis": "...",
      "based_on_literature": true/false,
      "literature_papers_cited": ["...", "..."],
      "relation_to_other_hypotheses": "..."
    }},
    ... (minstens 1, hoogstens {max_hypotheses} stuks — zoveel als het onderwerp
    ECHT vereist, niet meer)
  ]
}}
"""

PROGRAMME_REQUIRED_KEYS = ["topic", "overarching_question", "programme_rationale", "hypotheses"]
HYPOTHESIS_ENTRY_KEYS = [
    "hypothesis", "rationale_for_hypothesis", "based_on_literature",
    "literature_papers_cited", "relation_to_other_hypotheses",
]


def formulate_research_programme(topic: str, max_hypotheses: int = 3, model: str = MODEL,
                                  max_retries: int = 2) -> dict:
    literature_text, literature_path = load_literature_text(topic)

    if literature_text:
        context_block = f"""

LITERATUURSTUDIE voor dit onderwerp (gebruik dit als basis voor de hypotheses):
{literature_text}"""
    else:
        context_block = """

Er is GEEN literatuurstudie beschikbaar voor dit onderwerp. Formuleer de
deelhypotheses op basis van algemene domeinkennis, en zet "based_on_literature"
op false met een lege "literature_papers_cited"-lijst voor elke deelhypothese."""

    system_prompt = PROGRAMME_SYSTEM_PROMPT.format(max_hypotheses=max_hypotheses)
    user_prompt = f"""Onderzoeksonderwerp: {topic}{context_block}

Werk een onderzoeksprogramma uit met zoveel deelhypotheses als dit onderwerp ECHT
vereist (minstens 1, hoogstens {max_hypotheses}) — volgens de instructies uit de
systeemprompt. Kies vrij: één rijkere hypothese en één groter experiment is een
even geldige keuze als meerdere kleinere, samenhangende deelhypotheses."""

    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                max_tokens=3000 + attempt * 1500,  # DeepSeek is breedspraakiger in JSON dan GPT-4o (empirisch, 22 sep)
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
            )
            result = json.loads(response.choices[0].message.content)

            missing = [k for k in PROGRAMME_REQUIRED_KEYS if k not in result]
            if missing:
                raise ValueError(f"Ontbrekende velden in programma-output: {missing}")
            if not (1 <= len(result["hypotheses"]) <= max_hypotheses):
                raise ValueError(
                    f"Verwacht 1 t/m {max_hypotheses} deelhypotheses, kreeg er "
                    f"{len(result['hypotheses'])}"
                )
            for i, h in enumerate(result["hypotheses"]):
                missing_h = [k for k in HYPOTHESIS_ENTRY_KEYS if k not in h]
                if missing_h:
                    raise ValueError(f"Deelhypothese {i + 1}: ontbrekende velden {missing_h}")

            result["topic"] = topic
            result["literature_source_path"] = literature_path
            return result
        except Exception as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"Onderzoeksprogramma-generatie poging {attempt + 1} mislukt ({e}), "
                      f"probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                raise RuntimeError(
                    f"Kon geen geldig onderzoeksprogramma genereren na {max_retries + 1} pogingen: {e}"
                )


# ---------------------------------------------------------
# Opslaan + weergeven
# ---------------------------------------------------------

def save_research_programme(programme: dict, folder: str = "research_design/output") -> str:
    os.makedirs(folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = programme["topic"].replace(" ", "_").replace("/", "_")
    filename = f"{folder}/{safe_topic}_programme_{timestamp}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(programme, f, indent=2, ensure_ascii=False)

    print(f"Onderzoeksprogramma opgeslagen in: {filename}")
    return filename


def print_programme_summary(programme: dict):
    print(f"Onderwerp: {programme['topic']}")
    print(f"Overkoepelende onderzoeksvraag: {programme['overarching_question']}")
    print(f"Programma-rationale: {programme['programme_rationale']}")
    print(f"\n{len(programme['hypotheses'])} deelhypotheses:")
    for i, h in enumerate(programme["hypotheses"], start=1):
        print(f"\n  {i}. {h['hypothesis']}")
        print(f"     Gebaseerd op literatuur: {'ja' if h['based_on_literature'] else 'nee'}")
        print(f"     Verband met de andere: {h['relation_to_other_hypotheses']}")


# ---------------------------------------------------------
# Test
# ---------------------------------------------------------

if __name__ == "__main__":
    topic = sys.argv[1] if len(sys.argv) > 1 else "graph coloring algorithm optimization"

    programme = formulate_research_programme(topic, max_hypotheses=3)
    print_programme_summary(programme)
    save_research_programme(programme)
