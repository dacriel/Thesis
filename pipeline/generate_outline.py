import os
import sys
import json
import time
import glob
from datetime import datetime

# Zie interpretation/interpret_results.py voor waarom dit nodig is: de Windows-
# console-encoding kan anders crashen op bepaalde Unicode-tekens in AI-tekst.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from llm_providers import get_client_and_model  # noqa: E402

# Zie llm_providers.py: welke provider/model de "literature_outline"-stap
# gebruikt, staat daar centraal ingesteld.
client, MODEL = get_client_and_model("literature_outline")

# ---------------------------------------------------------
# STAP 1: Breed onderwerp opdelen in subonderwerpen
# ---------------------------------------------------------

OUTLINE_SYSTEM_PROMPT = """Je bent een academische onderzoeksassistent die helpt bij het
opstellen van de structuur (outline) van een literatuurstudie-hoofdstuk.

Je krijgt een BREED onderzoeksonderwerp. Jouw taak is dit onderwerp op te delen in
4 tot 6 concrete SUBONDERWERPEN die samen een logisch opgebouwd hoofdstuk vormen.

Elk subonderwerp moet:
1. Een duidelijk afgebakend deel van het brede onderwerp dekken, met minimale
   overlap met de andere subonderwerpen — samen dekken ze het brede onderwerp goed.
2. Specifiek genoeg zijn om DIRECT als arXiv-zoekquery te dienen. Deze subonderwerpen
   worden immers rechtstreeks gebruikt als zoektermen voor een arXiv-zoekopdracht die
   de termen met AND combineert. Vermijd dus vage of te algemene termen
   ("taalmodellen", "AI") en vermijd ook té lange, zin-achtige termen — gebruik
   korte, specifieke vakterminologie zoals die in paper-titels en -abstracts
   voorkomt (bv. "retrieval augmented generation", "factual consistency
   evaluation").
3. Realistisch voldoende academische literatuur op arXiv hebben: niet zo niche dat
   er nauwelijks papers over bestaan, maar ook niet zo breed dat het subonderwerp
   zelf weer een heel hoofdstuk zou vergen. Denk aan een subonderwerp waarvoor je
   redelijkerwijs een handvol relevante papers zou moeten kunnen vinden.
4. Samen een logische leesvolgorde vormen: bv. van algemeen/introducerend naar
   specifiek/technisch, of chronologisch volgens hoe het onderzoeksveld zich
   ontwikkeld heeft — kies wat het beste past bij dit onderwerp.

Voor elk subonderwerp geef je:
- "title": een korte, leesbare titel (3-8 woorden) die als sectiekop in het
  uiteindelijke hoofdstuk gebruikt kan worden.
- "search_queries": 2 of 3 ALTERNATIEVE zoekopdrachten voor hetzelfde subonderwerp, elk een
  lijst van 2-3 korte trefwoorden/vaktermen die samen met AND gecombineerd worden (geen
  volledige zin, wel de kernbegrippen). Varieer echt: andere synoniemen of vaktermen die
  auteurs in titels/abstracts gebruiken (bv. ["data augmentation", "few-shot"] en
  ["synthetic training data", "small datasets"]), zodat ook papers gevonden worden die een
  andere terminologie gebruiken.

Antwoord UITSLUITEND met geldige JSON in dit exacte formaat, zonder extra tekst of
markdown-codeblok eromheen:

{
  "subsections": [
    {"title": "...", "search_queries": [["...", "..."], ["...", "..."]]},
    ...
  ]
}
"""


def generate_outline(main_topic: str, model: str = MODEL, max_retries: int = 2) -> dict:
    user_prompt = f"""Breed onderzoeksonderwerp: {main_topic}

Deel dit onderwerp op in 4 tot 6 subonderwerpen volgens de instructies uit de
systeemprompt."""

    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                max_tokens=1200,
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": OUTLINE_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
            )
            parsed = json.loads(response.choices[0].message.content)
            subsections_raw = parsed["subsections"]

            if not (4 <= len(subsections_raw) <= 6):
                raise ValueError(
                    f"Verwacht 4-6 subonderwerpen, kreeg er {len(subsections_raw)}"
                )

            subsections = []
            for i, item in enumerate(subsections_raw, start=1):
                queries = [[str(t) for t in q] for q in (item.get("search_queries") or [])
                           if isinstance(q, list) and q]
                if not queries:
                    raise ValueError(f"Subonderwerp {i} heeft geen geldige search_queries")
                subsections.append({
                    "title": item["title"],
                    "search_queries": queries[:3],
                    "search_terms": queries[0],  # achterwaarts compatibel (oudere code/outlines)
                    "order": i,
                })
            return {"main_topic": main_topic, "subsections": subsections}

        except Exception as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"Outline-generatie poging {attempt + 1} mislukt ({e}), probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                raise RuntimeError(
                    f"Kon geen geldige outline genereren na {max_retries + 1} pogingen: {e}"
                )


# ---------------------------------------------------------
# STAP 2: Opslaan
# ---------------------------------------------------------

def save_outline(outline: dict, folder: str = "data/outlines") -> str:
    os.makedirs(folder, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = outline["main_topic"].replace(" ", "_").replace("/", "_")
    filename = f"{folder}/outline_{safe_topic}_{timestamp}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(outline, f, indent=2, ensure_ascii=False)

    print(f"\nOutline opgeslagen in: {filename}")
    return filename


def find_latest_outline(folder: str = "data/outlines") -> str:
    files = glob.glob(os.path.join(folder, "outline_*.json"))
    if not files:
        raise FileNotFoundError(
            f"Geen outline-bestanden gevonden in '{folder}'. Draai eerst generate_outline.py."
        )
    return max(files, key=os.path.getmtime)


def load_outline(filepath: str) -> dict:
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


# ---------------------------------------------------------
# Alles samen
# ---------------------------------------------------------

if __name__ == "__main__":
    main_topic = "parameter-efficient fine-tuning of large language models"

    print(f"Outline genereren voor: {main_topic}")
    outline = generate_outline(main_topic)

    print("\n=== GEGENEREERDE OUTLINE ===")
    for sub in outline["subsections"]:
        print(f"{sub['order']}. {sub['title']}")
        print(f"   search_queries: {sub['search_queries']}")

    save_outline(outline)
