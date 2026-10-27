import os
import sys
import json
import glob
from datetime import datetime

# Zie interpretation/interpret_results.py voor waarom dit nodig is: de Windows-
# console-encoding kan anders crashen op bepaalde Unicode-tekens in AI-tekst.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from llm_providers import get_client_and_model  # noqa: E402
import paths  # noqa: E402

# Zie llm_providers.py: welke provider/model de "literature_chapter_writing"
# -stap gebruikt, staat daar centraal ingesteld.
client, MODEL = get_client_and_model("literature_chapter_writing")

# ---------------------------------------------------------
# STAP 1: Output van literature_study.py inladen
# ---------------------------------------------------------

def find_latest_output(folder: str = paths.PAPERS) -> str:
    files = glob.glob(os.path.join(folder, "*.json"))
    if not files:
        raise FileNotFoundError(
            f"Geen JSON-bestanden gevonden in '{folder}'. Draai eerst literature_study.py."
        )
    return max(files, key=os.path.getmtime)


def load_results(filepath: str) -> list[dict]:
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def topic_from_filename(filepath: str) -> str:
    stem = os.path.splitext(os.path.basename(filepath))[0]
    # stem = "<safe_topic>_<YYYYMMDD>_<HHMMSS>" -> laatste 2 delen zijn de timestamp
    parts = stem.split("_")
    safe_topic = "_".join(parts[:-2]) if len(parts) > 2 else stem
    return safe_topic.replace("_", " ")


# ---------------------------------------------------------
# STAP 2: Bruikbare papers filteren en formatteren
# ---------------------------------------------------------

def usable_papers(results: list[dict]) -> list[dict]:
    usable = []
    for r in results:
        summary = r.get("summary")
        if not r.get("relevant"):
            continue
        if not summary or summary.startswith("Geen volledige tekst beschikbaar"):
            continue
        usable.append(r)
    return usable


def format_authoryear(authors: list[str], year) -> str:
    if not authors:
        return f"(Unknown, {year})"
    last_name = authors[0].split()[-1]
    if len(authors) == 1:
        return f"({last_name}, {year})"
    return f"({last_name} et al., {year})"


def format_publication_status(paper: dict) -> str:
    check = paper.get("publication_check")
    # Sinds 26 okt 2026 kunnen papers ook enkel via OpenAlex gevonden zijn (niet op arXiv).
    kind = "arXiv preprint" if paper.get("source", "arxiv") == "arxiv" or "arxiv.org" in str(paper.get("paper_id", "")) \
        else "preprint/unreviewed publication"
    if not check or check.get("status") != "gevonden":
        return f"{kind} (no peer-reviewed publication found via OpenAlex)"
    if check.get("is_likely_peer_reviewed"):
        venue = check.get("venue") or "a journal/conference"
        return f"peer reviewed, published in {venue}"
    return f"{kind} (found on OpenAlex, but no peer-reviewed venue)"


def format_paper_block(index: int, paper: dict) -> str:
    authoryear = format_authoryear(paper.get("authors", []), paper.get("published_year"))
    return f"""PAPER {index}
Title: {paper['title']}
Authors: {', '.join(paper.get('authors', []))}
Year: {paper.get('published_year')}
Cite as: {authoryear}
Publication status: {format_publication_status(paper)}

{paper['summary']}
"""


def format_references(papers: list[dict]) -> str:
    lines = ["## References", ""]
    for paper in papers:
        authors = ", ".join(paper.get("authors", [])) or "Unknown"
        # Eén link zonder spaties: write_latex_project.py parst deze regel terug naar BibTeX.
        lines.append(
            f"- {authors} ({paper.get('published_year')}). *{paper['title']}*. "
            f"{paper.get('paper_id') or paper.get('arxiv_id')} — {format_publication_status(paper)}."
        )
    return "\n".join(lines)


# ---------------------------------------------------------
# STAP 3: Literatuurstudie laten schrijven door het model
# ---------------------------------------------------------

CHAPTER_SYSTEM_PROMPT = """Je bent een academische onderzoeksassistent die een
literatuurstudie (literature review) schrijft voor een masterproef/thesis.

Je krijgt een verzameling gestructureerde extracties van wetenschappelijke papers rond
hetzelfde onderzoeksonderwerp. Elke extractie bevat: onderzoeksvraag, methodologie,
resultaten, beperkingen, en enkele letterlijke citaten.

Je taak: schrijf een samenhangende, vloeiende literatuurstudie (GEEN paper-per-paper
opsomming) die:
- de papers thematisch groepeert en met elkaar in verband brengt (overeenkomsten,
  verschillen, spanningen, evoluties in de aanpak)
- vergelijkt hoe de verschillende papers hun onderzoeksvraag aanpakken en welke
  methodologische keuzes ze maken
- de belangrijkste resultaten bespreekt en waar relevant naast elkaar legt
- expliciet de gezamenlijke beperkingen/hiaten in de literatuur bespreekt
- eindigt met een korte synthese: wat leren we uit deze papers samen, en welke hiaten
  blijven open
  
- Trek geen nieuwe conclusies die niet expliciet uit meerdere extracties volgen.
- Vermijd eigen interpretaties of waardeoordelen zoals "innovatief", "belangrijk",
  "essentieel", "transformerend", "kritisch", tenzij een extractie dit expliciet
  vermeldt of deze kwalificatie duidelijk onderbouwd wordt door meerdere papers.
- Wanneer je een synthese maakt, moet deze rechtstreeks afleidbaar zijn uit de
  besproken papers en mag ze geen nieuwe inhoud introduceren.
  
  Vergelijk papers expliciet waar mogelijk:
- welke onderzoeksvragen overlappen?
- waarin verschillen de methodologieën?
- ondersteunen of nuanceren de resultaten elkaar?
- behandelen papers verschillende aspecten van hetzelfde probleem?
- zijn er tegenstrijdigheden of complementariteiten?
Als de extracties onvoldoende informatie bevatten om papers rechtstreeks te vergelijken,
forceer dan geen vergelijking. Benoem in dat geval eenvoudig dat de papers verschillende
aspecten van het onderwerp behandelen.

BELANGRIJKE REGELS:
- Gebruik UITSLUITEND informatie uit de gegeven extracties. Verzin geen cijfers,
  resultaten of claims die niet expliciet vermeld worden.
- Elke extractie vermeldt een "Publication status" (peer reviewed gepubliceerd, of
  nog een arXiv-preprint). Wees hier TRANSPARANT over: als een belangrijke,
  stellige claim of cijfer STEUNT op een paper dat nog geen peer-reviewed
  publicatie is (enkel een preprint), benoem dat expliciet (bv. "hoewel dit
  vooralsnog enkel als preprint gepubliceerd is..."). Je hoeft dit niet bij elke
  zin te herhalen, maar verzwijg het niet bij kernclaims van het hoofdstuk.
- Verwijs naar een paper met de gegeven "Cite as"-notatie, bv. (Sun et al., 2023).
- Citeer spaarzaam en enkel de letterlijke citaten die je hebt gekregen, tussen
  aanhalingstekens, met bronvermelding.
- Als er maar één paper beschikbaar is, schrijf dan een korte maar kwalitatieve
  bespreking van dat paper in literatuurstudie-stijl (met synthese en kritische blik),
  in plaats van te doen alsof er meerdere perspectieven zijn.
- Schrijf in het Engels, in academische, vloeiende stijl: doorlopende tekst met
  alinea's en eventueel tussenkopjes, geen bullet points.
- Output in Markdown met een titel (# ...) en eventuele tussenkopjes (## ...). Voeg
  ZELF geen referentielijst toe aan het einde, die wordt apart toegevoegd.
"""


def write_literature_chapter(topic: str, papers: list[dict], model: str = MODEL) -> str:
    paper_blocks = "\n\n".join(
        format_paper_block(i, paper) for i, paper in enumerate(papers, start=1)
    )
    user_prompt = f"""Onderzoeksonderwerp: {topic}

Hieronder volgen de extracties van {len(papers)} paper(s):

{paper_blocks}"""

    response = client.chat.completions.create(
        model=model,
        max_tokens=2000,
        messages=[
            {"role": "system", "content": CHAPTER_SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
    )
    return response.choices[0].message.content


# ---------------------------------------------------------
# STAP 4: Opslaan
# ---------------------------------------------------------

def save_chapter(topic: str, chapter_text: str, folder: str = paths.CHAPTERS) -> str:
    os.makedirs(folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = topic.replace(" ", "_").replace("/", "_")
    filename = f"{folder}/{safe_topic}_{timestamp}.md"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(chapter_text)

    print(f"\nLiteratuurstudie opgeslagen in: {filename}")
    return filename


# ---------------------------------------------------------
# Alles samen
# ---------------------------------------------------------

if __name__ == "__main__":
    output_file = find_latest_output()
    print(f"Resultaten inladen uit: {output_file}")

    results = load_results(output_file)
    topic = topic_from_filename(output_file)

    papers = usable_papers(results)
    print(f"{len(papers)} van de {len(results)} papers zijn bruikbaar voor de literatuurstudie.")

    if not papers:
        print("Geen bruikbare papers gevonden. Draai eerst literature_study.py met relevante resultaten.")
    else:
        print("\nLiteratuurstudie laten schrijven door het model...")
        chapter = write_literature_chapter(topic, papers)

        references = format_references(papers)
        full_chapter = f"{chapter}\n\n{references}\n"

        print("\n" + "=" * 80)
        print(full_chapter)

        save_chapter(topic, full_chapter)
