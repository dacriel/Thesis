import os
import sys
import json
import time
import glob
from datetime import datetime
from dotenv import load_dotenv

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from llm_providers import get_client_and_model  # noqa: E402
import paths  # noqa: E402

# Zie interpretation/interpret_results.py voor waarom dit nodig is: de Windows-
# console-encoding kan anders crashen op bepaalde Unicode-tekens in AI-tekst.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

load_dotenv()

# Zie llm_providers.py: welke provider/model de "hypothesis_formulation"-stap
# gebruikt, staat daar centraal ingesteld.
client, MODEL = get_client_and_model("hypothesis_formulation")


# ---------------------------------------------------------
# STAP 0: Literatuurstudie inladen (indien beschikbaar) — zelfde patroon als
# find_latest_file() in thesis_writing/write_thesis_chapters.py
# ---------------------------------------------------------
# Dit is de eerste plek waar de twee pipelines (literatuurstudie + experiment)
# elkaar rechtstreeks voeden: de hypothese wordt, waar mogelijk, gebaseerd op
# een concrete bevinding/hiaat uit de al bestaande literatuurstudie in plaats
# van enkel op de kale onderwerpsnaam.

def find_literature_chapter(topic: str, folder: str = paths.CHAPTERS) -> str | None:
    safe_topic = topic.replace(" ", "_").replace("/", "_")
    files = glob.glob(os.path.join(folder, f"{safe_topic}_*.md"))
    if not files:
        return None
    return max(files, key=os.path.getmtime)


def load_literature_text(topic: str) -> tuple[str | None, str | None]:
    """Geeft (tekst, bestandspad) terug, of (None, None) als er geen
    literatuurstudie voor dit onderwerp gevonden werd."""
    path = find_literature_chapter(topic)
    if not path:
        return None, None
    with open(path, encoding="utf-8") as f:
        return f.read(), path


# ---------------------------------------------------------
# STAP 1: Hypothese-agent — EERSTE stap van het wetenschappelijk proces
# ---------------------------------------------------------
# Dit gebeurt bewust VOOR er over methodologie of implementatie nagedacht wordt
# (zie research_design/design_experiment.py voor die latere stappen). Zelfde
# grondingsfilosofie als de rest van het project: geen verzonnen bevindingen,
# expliciet aangeven of de hypothese op literatuur steunt of niet.

HYPOTHESIS_SYSTEM_PROMPT = """Je bent een onderzoeksmethodoloog die, gegeven een
CS-onderzoeksonderwerp (en, indien beschikbaar, de bijhorende literatuurstudie),
een concrete, toetsbare HYPOTHESE formuleert. Dit is de EERSTE stap van het
wetenschappelijk proces — een latere, aparte stap zal op basis van jouw hypothese
een methodologie ontwerpen, en nog een latere stap zal die implementeren. Jij
ontwerpt dus GEEN methodologie en schrijft GEEN code, enkel de hypothese zelf.

Een goede hypothese:
- Is een SPECIFIEKE, falsifieerbare bewering over een verwacht effect of verband
  (bv. "X verbetert Y" of "X presteert beter dan Z op metriek W"), GEEN vage
  onderzoeksvraag en GEEN algemene beschrijving van het onderwerp.
- Is OPERATIONALISEERBAAR: noem de te meten grootheid (metriek) en de vergelijking, zodat
  duidelijk is wat als bevestiging of verwerping telt (bv. "significant hogere nauwkeurigheid
  over meerdere seeds"), niet enkel "X verbetert Y".
- Is toetsbaar op CPU-schaal: het beweerde effect moet ook bij een realistisch op CPU
  uitvoerbaar experiment kunnen optreden en meetbaar zijn. Een effect dat pas bij zeer grote
  modellen of datasets verschijnt, is hier NIET toetsbaar.
- Is beperkt genoeg om binnen een VOLLEDIG geautomatiseerd experiment
  (haalbaar op een gewone CPU-machine: 2 kernen, geen GPU, geen vaste tijdslimiet;
  geen mens tussenbeide, geen fysieke hardware) getoetst te kunnen worden. Gaat het over
  hardware, formuleer dan over meetbare proxies (modelgrootte, parameters, MACs,
  CPU-latency), niet over een echt toestel of echte energiemeting.
- Is, ALS een literatuurstudie is meegegeven, EXPLICIET geïnspireerd door of
  gebaseerd op een concrete bevinding, spanning, of hiaat uit die literatuur.
  Verwijs naar de specifieke paper(s) met hun "Citeer als"-notatie (bv. "op basis
  van de bevinding van Asik et al. (2020) dat...").
- Is, ALS er GEEN literatuurstudie is meegegeven, een redelijke hypothese
  gebaseerd op algemene domeinkennis over het onderwerp — vermeld dit dan
  expliciet via "based_on_literature": false, doe niet alsof er wel
  literatuuronderbouwing is.

BELANGRIJKE REGELS:
- Verzin GEEN specifieke bevindingen, cijfers, of paper-namen uit de literatuur
  die niet letterlijk in de gegeven tekst staan.
- De hypothese moet concreet en toetsbaar genoeg zijn dat een volgend systeem
  er zonder verdere verduidelijking een methodologie voor kan ontwerpen.
- Als de literatuurstudie meerdere mogelijke hypotheses suggereert, kies de
  hypothese die het meest concreet en het best op CPU-schaal toetsbaar is.

Antwoord UITSLUITEND met geldige JSON, zonder extra tekst of markdown-codeblok,
in dit exacte formaat:
{
  "topic": "...",
  "hypothesis": "...",
  "rationale_for_hypothesis": "...",
  "based_on_literature": true/false,
  "literature_papers_cited": ["...", "..."]
}
"""

HYPOTHESIS_REQUIRED_KEYS = [
    "topic", "hypothesis", "rationale_for_hypothesis",
    "based_on_literature", "literature_papers_cited",
]


def formulate_hypothesis(topic: str, model: str = MODEL, max_retries: int = 2) -> dict:
    literature_text, literature_path = load_literature_text(topic)

    if literature_text:
        context_block = f"""

LITERATUURSTUDIE voor dit onderwerp (gebruik dit als basis voor de hypothese):
{literature_text}"""
    else:
        context_block = """

Er is GEEN literatuurstudie beschikbaar voor dit onderwerp. Formuleer een
hypothese op basis van algemene domeinkennis, en zet "based_on_literature" op
false met een lege "literature_papers_cited"-lijst."""

    user_prompt = f"""Onderzoeksonderwerp: {topic}{context_block}

Formuleer een hypothese volgens de instructies uit de systeemprompt."""

    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                max_tokens=1200 + attempt * 600,  # DeepSeek is breedspraakiger in JSON dan GPT-4o (empirisch, 22 sep)
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": HYPOTHESIS_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
            )
            result = json.loads(response.choices[0].message.content)

            missing = [k for k in HYPOTHESIS_REQUIRED_KEYS if k not in result]
            if missing:
                raise ValueError(f"Ontbrekende velden in hypothese-output: {missing}")

            result["topic"] = topic  # zeker het originele onderwerp, geen parafrase
            result["literature_source_path"] = literature_path
            return result
        except Exception as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"Hypothese-generatie poging {attempt + 1} mislukt ({e}), probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                raise RuntimeError(f"Kon geen geldige hypothese genereren na {max_retries + 1} pogingen: {e}")


# ---------------------------------------------------------
# STAP 2: Opslaan + weergeven
# ---------------------------------------------------------

def save_hypothesis(hypothesis: dict, folder: str = paths.RESEARCH_DESIGN) -> str:
    os.makedirs(folder, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = hypothesis["topic"].replace(" ", "_").replace("/", "_")
    filename = f"{folder}/{safe_topic}_hypothesis_{timestamp}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(hypothesis, f, indent=2, ensure_ascii=False)

    print(f"Hypothese opgeslagen in: {filename}")
    return filename


def print_hypothesis_summary(hypothesis: dict):
    print(f"Onderwerp: {hypothesis['topic']}")
    print(f"Hypothese: {hypothesis['hypothesis']}")
    print(f"Rationale: {hypothesis['rationale_for_hypothesis']}")
    print(f"Gebaseerd op literatuur: {'ja' if hypothesis['based_on_literature'] else 'nee'}")
    if hypothesis["literature_papers_cited"]:
        print(f"Geciteerde papers: {', '.join(hypothesis['literature_papers_cited'])}")


# ---------------------------------------------------------
# Test met 2 onderwerpen: één MET, één ZONDER bestaande literatuurstudie
# ---------------------------------------------------------

if __name__ == "__main__":
    test_topics = [
        "graph coloring algorithm optimization",  # heeft al een literatuurstudie
        "federated learning privacy attacks",     # heeft (waarschijnlijk) nog geen literatuurstudie
    ]

    for topic in test_topics:
        print("=" * 80)
        print(f"ONDERWERP: {topic}")
        print("=" * 80)

        hypothesis = formulate_hypothesis(topic)
        print_hypothesis_summary(hypothesis)
        save_hypothesis(hypothesis)
        print()
