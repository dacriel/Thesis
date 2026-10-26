import os
import sys
import time

# Zie interpretation/interpret_results.py voor waarom dit nodig is: de Windows-
# console-encoding kan anders crashen op bepaalde Unicode-tekens in AI-tekst.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from literature_study import (
    search_arxiv,
    is_relevant,
    get_full_text,
    extract_deep_summary,
    check_hallucination,
    save_results,
)
from generate_outline import find_latest_outline, load_outline
from check_publication_status import check_publication_status

class SubsectionSearchError(Exception):
    """De arXiv-zoekopdracht voor één subonderwerp mislukte definitief."""


# ---------------------------------------------------------
# Kleine retry-wrapper rond model-calls
# ---------------------------------------------------------
# De orchestrator doet veel meer API-calls dan één losse pipeline-run (elk
# subonderwerp doorloopt de volledige literature_study.py-pipeline), en loopt
# dus vaker tegen rate limits aan. Dezelfde backoff-stijl als get_full_text()
# in literature_study.py, maar generiek toepasbaar op elke model-call.

def call_with_retry(fn, *args, max_retries: int = 2, **kwargs):
    for attempt in range(max_retries + 1):
        try:
            return fn(*args, **kwargs)
        except Exception as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"  API-call '{fn.__name__}' mislukt ({e}), probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                raise


# ---------------------------------------------------------
# Eén paper volledig verwerken, met hergebruik via de gedeelde cache
# ---------------------------------------------------------

def build_paper_result(paper, relevant: bool, full_text_extracted: bool = False,
                        summary=None, hallucination_check=None, publication_check=None) -> dict:
    return {
        "title": paper.title,
        "arxiv_id": paper.entry_id,
        "categories": paper.categories,
        "published_year": paper.published.year,
        "authors": [a.name for a in paper.authors],
        "abstract": paper.summary,
        "relevant": relevant,
        "full_text_extracted": full_text_extracted,
        "summary": summary,
        "hallucination_check": hallucination_check,
        "publication_check": publication_check,
    }


def process_paper(paper, cache: dict) -> dict:
    """
    Verwerkt één paper volledig (full text -> deep summary -> hallucinatie-check),
    of hergebruikt een eerder verwerkt resultaat uit de GEDEELDE cache als dit
    paper al in een vorig subonderwerp aan bod kwam. Dit voorkomt dubbele kosten
    en zorgt dat hetzelfde paper consistent behandeld wordt over subsecties heen.
    """
    arxiv_id = paper.entry_id

    if arxiv_id in cache:
        print(f"  -> Al eerder verwerkt in een andere subsectie, hergebruik extractie: {paper.title}")
        result = dict(cache[arxiv_id])
        result["relevant"] = True
        return result

    print(f"  Volledige tekst ophalen voor: {paper.title}")
    full_text = get_full_text(paper)

    print("  Publicatiestatus controleren via OpenAlex...")
    # Mag de pipeline nooit laten crashen (zie check_publication_status.py) --
    # dit is een verrijking van de literatuurstudie, geen harde vereiste. Zelfs
    # als de retries in check_publication_status() zelf uitgeput raken (bv. een
    # herhaaldelijk falende LLM-titelmatch-call), moet de rest van dit paper
    # (samenvatting, hallucinatiecheck) toch gewoon doorgaan.
    try:
        publication_check = call_with_retry(
            check_publication_status, paper.title,
            authors=[a.name for a in paper.authors], year=paper.published.year,
        )
    except Exception as e:
        print(f"    Publicatiestatus-check definitief mislukt ({e}), blijft onbekend.")
        publication_check = {
            "status": "fout", "venue": None, "publication_types": None,
            "is_likely_peer_reviewed": None, "openalex_id": None,
        }
    print(f"    -> {publication_check['status']}"
          + (f", venue: {publication_check['venue']}" if publication_check.get("venue") else ""))

    if full_text is None:
        print("  Val terug op extractie op basis van abstract...")
        summary = call_with_retry(
            extract_deep_summary, paper.title,
            paper.abstract if hasattr(paper, "abstract") else paper.summary
        )
        check = call_with_retry(check_hallucination, paper.summary, summary)
        result = build_paper_result(paper, relevant=True, full_text_extracted=False,
                                     summary=summary, hallucination_check=check,
                                     publication_check=publication_check)
    else:
        summary = call_with_retry(extract_deep_summary, paper.title, full_text)
        check = call_with_retry(check_hallucination, full_text, summary)
        result = build_paper_result(paper, relevant=True, full_text_extracted=True,
                                     summary=summary, hallucination_check=check,
                                     publication_check=publication_check)

    cache[arxiv_id] = result
    return result


# ---------------------------------------------------------
# Zoeken met fallback: query geleidelijk verbreden bij 0 resultaten
# ---------------------------------------------------------
# build_and_query() in literature_study.py combineert elke term als EXACTE
# quoted phrase met AND. Met 3 termen moeten dus 3 exacte woordgroepen
# letterlijk tegelijk in hetzelfde paper voorkomen — dat levert in de praktijk
# vaak 0 resultaten op. Bij 0 resultaten laten we de laatste term(en) vallen
# tot er wel resultaten zijn (of er nog maar 1 term overblijft).

def search_with_fallback(terms: list[str], max_results: int, category: str | None) -> list:
    current_terms = list(terms)

    while current_terms:
        # Bewust GEEN call_with_retry() hier: search_arxiv() wacht zelf lang bij
        # rate limiting (zie literature_study.py). Een extra snelle retry-laag
        # erbovenop was net wat arXiv deed blokkeren (HTTP 406).
        papers = search_arxiv(terms=current_terms, max_results=max_results, category=category)
        if papers:
            if len(current_terms) < len(terms):
                print(f"  (Query verbreed: {terms} gaf 0 resultaten, "
                      f"gebruikt is {current_terms})")
            return papers
        if len(current_terms) == 1:
            break
        current_terms = current_terms[:-1]

    return []


# ---------------------------------------------------------
# Eén subonderwerp doorlopen
# ---------------------------------------------------------

def run_subsection(subsection: dict, main_topic: str, cache: dict,
                    max_results: int = 5, category: str | None = None) -> list[dict]:
    title = subsection["title"]
    terms = subsection["search_terms"]
    # Geef is_relevant() zowel het hoofdonderwerp als het specifieke subonderwerp
    # mee, zodat relevantie beoordeeld wordt binnen de context van het hoofdstuk.
    relevance_topic = f"{main_topic} (specifiek subonderwerp: {title})"

    print("=" * 80)
    print(f"SUBONDERWERP {subsection['order']}: {title}")
    print(f"Zoektermen: {terms}")

    # Eén subonderwerp waarvoor arXiv onbereikbaar blijft, mag de andere niet
    # meesleuren: vroeger liet zo'n fout de VOLLEDIGE literatuurstudie falen.
    # De aanroeper (run_pipeline_for_outline) houdt bij welke subonderwerpen
    # mislukten en geeft pas op als ze ALLEMAAL mislukten.
    try:
        papers = search_with_fallback(terms, max_results, category)
    except Exception as e:
        print(f"arXiv-zoekopdracht voor dit subonderwerp definitief mislukt ({e}) -- "
              f"subonderwerp wordt zonder papers verdergezet.")
        raise SubsectionSearchError(str(e)) from e
    if not papers:
        print("Geen papers gevonden voor dit subonderwerp, zelfs niet na het verbreden van de query.")
        return []

    results = []
    for paper in papers:
        print(f"\nTitel: {paper.title}")
        relevant = call_with_retry(is_relevant, relevance_topic, paper.title, paper.summary)
        print("Relevant volgens model:", "JA" if relevant else "NEE")

        if not relevant:
            results.append(build_paper_result(paper, relevant=False))
            continue

        results.append(process_paper(paper, cache))

    return results


# ---------------------------------------------------------
# Volledige outline doorlopen + overkoepelende paper-index bijhouden
# ---------------------------------------------------------

def save_paper_index(main_topic: str, paper_subsections: dict, folder: str,
                     failed_searches: dict | None = None) -> str:
    import json
    from datetime import datetime

    os.makedirs(folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{folder}/paper_index_{timestamp}.json"

    index = {
        "main_topic": main_topic,
        "generated_at": timestamp,
        "papers": paper_subsections,
        # Subonderwerpen waarvoor arXiv onbereikbaar bleef (geen papers wegens een
        # fout, niet omdat er geen literatuur bestaat) -- belangrijk voor de evaluatie.
        "failed_searches": failed_searches or {},
    }

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(index, f, indent=2, ensure_ascii=False)

    print(f"\nOverkoepelende paper-index opgeslagen in: {filename}")
    return filename


def run_pipeline_for_outline(outline: dict, max_results: int = 5,
                              category: str | None = None,
                              base_output_folder: str = "data/papers") -> str:
    main_topic = outline["main_topic"]
    safe_main_topic = main_topic.replace(" ", "_").replace("/", "_")
    output_folder = os.path.join(base_output_folder, safe_main_topic)

    cache: dict = {}               # arxiv_id -> volledig resultaat, gedeeld over ALLE subonderwerpen
    paper_subsections: dict = {}   # arxiv_id -> {"title": ..., "used_in": [subsectie-titels]}
    failed_searches: dict = {}     # subsectie-titel -> foutmelding (arXiv onbereikbaar)

    subsections = sorted(outline["subsections"], key=lambda s: s["order"])

    for subsection in subsections:
        try:
            sub_results = run_subsection(subsection, main_topic, cache,
                                          max_results=max_results, category=category)
        except SubsectionSearchError as e:
            failed_searches[subsection["title"]] = str(e)
            sub_results = []

        for r in sub_results:
            if not r["relevant"]:
                continue
            entry = paper_subsections.setdefault(
                r["arxiv_id"], {"title": r["title"], "used_in": []}
            )
            entry["used_in"].append(subsection["title"])

        # Ook bij een mislukte zoekopdracht een (leeg) bestand wegschrijven:
        # generate_chapter.py verwacht er één per subonderwerp en schrijft voor
        # een leeg subonderwerp gewoon een eerlijke "geen papers"-zin.
        save_results(subsection["title"], sub_results, folder=output_folder)

    if failed_searches and len(failed_searches) == len(subsections):
        raise RuntimeError(
            f"arXiv-zoekopdracht mislukte voor ALLE {len(subsections)} subonderwerpen "
            f"(eerste fout: {next(iter(failed_searches.values()))})."
        )
    if failed_searches:
        print(f"\nWAARSCHUWING: arXiv-zoekopdracht mislukte voor {len(failed_searches)}/"
              f"{len(subsections)} subonderwerp(en): {', '.join(failed_searches)}")

    return save_paper_index(main_topic, paper_subsections, folder=output_folder,
                            failed_searches=failed_searches)


# ---------------------------------------------------------
# Alles samen
# ---------------------------------------------------------

if __name__ == "__main__":
    outline_file = find_latest_outline()
    print(f"Outline inladen uit: {outline_file}")

    outline = load_outline(outline_file)
    print(f"Hoofdonderwerp: {outline['main_topic']}")
    print(f"{len(outline['subsections'])} subonderwerpen gevonden.\n")

    run_pipeline_for_outline(outline, max_results=4, category=None)
