import os
import sys
import time
import json
import urllib.request
import urllib.parse
from urllib.error import HTTPError, URLError
from dotenv import load_dotenv

# Zie interpretation/interpret_results.py voor waarom dit nodig is: de Windows-
# console-encoding kan anders crashen op bepaalde Unicode-tekens in AI-tekst.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

load_dotenv()

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from llm_providers import get_client_and_model  # noqa: E402

# Zie llm_providers.py: welke provider/model de "literature_publication_status"
# -stap gebruikt (licht -- enkel bevestigen of een gevonden kandidaat echt
# hetzelfde paper is), staat daar centraal ingesteld.
client, MODEL = get_client_and_model("literature_publication_status")

# ---------------------------------------------------------
# Waarom dit een APARTE, TWEEDE databron is (naast arXiv)
# ---------------------------------------------------------
# arXiv-preprints zijn NIET peer reviewed — een terechte opmerking van de
# promotoren. Deze module bevraagt OpenAlex (een onafhankelijke, gratis, volledig
# open academische databank -- geen API-key vereist, in tegenstelling tot
# Semantic Scholar, waarvoor een aangevraagde key nooit bevestigd raakte) om VOOR
# elk gevonden paper te bepalen of het ondertussen peer reviewed gepubliceerd is
# (tijdschrift/conferentie), i.p.v. enkel te vertrouwen op de arXiv-listing zelf.
# Dit is een FEITELIJKE, API-gebaseerde check — het taalmodel wordt enkel gebruikt
# om te bevestigen dat een gevonden kandidaat ook echt hetzelfde paper is (titels
# matchen niet altijd exact tussen bronnen).
#
# OpenAlex-datakwaliteit is niet perfect (zelfs een paper als "Attention Is All
# You Need" staat er soms als "preprint" geclassificeerd omdat de venue-koppeling
# ontbreekt) -- deze module claimt dus bewust GEEN peer review als het niet
# duidelijk uit de data blijkt, in plaats van te gokken. Dat is de veilige kant
# om op te vergissen, gegeven waarom deze check bestaat.

OPENALEX_WORKS_URL = "https://api.openalex.org/works"
# Optioneel: een e-mailadres in de "polite pool" geeft hogere rate-limits bij
# OpenAlex. Bewust NIET hardcoded (geen persoonsgegevens in de codebase) --
# enkel gebruikt als de gebruiker het zelf in .env zet.
OPENALEX_MAILTO = os.getenv("OPENALEX_MAILTO")

PEER_REVIEWED_WORK_TYPES = {"article", "proceedings-article", "conference-paper", "book-chapter", "review", "monograph"}
PEER_REVIEWED_SOURCE_TYPES = {"journal", "conference"}


def _fetch_openalex_candidates(title: str, limit: int = 3, max_retries: int = 2) -> list[dict]:
    params = {"search": title, "per_page": limit}
    if OPENALEX_MAILTO:
        params["mailto"] = OPENALEX_MAILTO
    url = f"{OPENALEX_WORKS_URL}?{urllib.parse.urlencode(params)}"

    for attempt in range(max_retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "thesis-research-agent/1.0"})
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                return data.get("results", []) or []
        except (HTTPError, URLError, TimeoutError, json.JSONDecodeError) as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"    OpenAlex-opzoeking mislukt ({e}), probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                print(f"    OpenAlex-opzoeking definitief mislukt ({e}), publicatiestatus blijft onbekend.")
                return []
    return []


def _candidate_authors(candidate: dict) -> list[str]:
    return [
        a.get("author", {}).get("display_name", "")
        for a in candidate.get("authorships", []) or []
        if a.get("author", {}).get("display_name")
    ]


def _is_same_paper(original_title: str, original_authors: list[str] | None, original_year,
                    candidate: dict, model: str = MODEL) -> bool:
    """
    Titel-match ALLEEN is niet betrouwbaar genoeg gebleken: "Vertex Ordering
    Algorithms for Graph Coloring Problem" (Asik et al., 2020) werd door een
    titel-only check onterecht gelijkgesteld aan het compleet andere, oudere
    "Smallest-last ordering and clustering and graph coloring algorithms"
    (Matula & Beck, 1983) — twee papers over hetzelfde thema, maar niet
    hetzelfde werk. Auteurs + jaar meegeven maakt dit een veel strenger,
    betrouwbaarder criterium dan titel-gelijkenis alleen.
    """
    candidate_title = candidate.get("title") or candidate.get("display_name") or ""
    candidate_authors = _candidate_authors(candidate)
    candidate_year = candidate.get("publication_year")

    prompt = f"""Paper 1 (van arXiv):
Titel: {original_title}
Auteurs: {', '.join(original_authors) if original_authors else '(onbekend)'}
Jaar: {original_year if original_year else '(onbekend)'}

Paper 2 (kandidaat van OpenAlex):
Titel: {candidate_title}
Auteurs: {', '.join(candidate_authors) if candidate_authors else '(onbekend)'}
Jaar: {candidate_year if candidate_year else '(onbekend)'}

Zijn dit HETZELFDE paper (dezelfde publicatie door dezelfde auteurs), niet enkel
twee verschillende papers over een gelijkaardig onderwerp?
- Een gelijkende titel maar DUIDELIJK ANDERE auteurs betekent NEE, ook al lijkt
  het onderwerp sterk op elkaar (bv. twee onafhankelijke papers over hetzelfde
  thema, tientallen jaren na elkaar, door andere auteurs).
- Een verschil van 1-2 jaar bij overeenkomende auteurs en titel is GEEN reden
  voor NEE — dat is precies het normale, verwachte tijdsverschil tussen een
  arXiv-preprint en de latere peer-reviewed publicatie van datzelfde werk.
Antwoord met exact één woord: JA of NEE."""
    response = client.chat.completions.create(
        model=model, max_tokens=5,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content.strip().upper().startswith("JA")


def _extract_venue(work: dict) -> tuple[str | None, bool]:
    """
    Geeft (venue_naam, is_peer_reviewed) terug. "is_peer_reviewed" steunt
    PRIMAIR op het top-level work-"type" van OpenAlex (bv. "conference-paper",
    "article") — betrouwbaarder gebleken dan het source-"type"-veld, dat vaak
    generieke labels zoals "book series" geeft voor legitieme, peer-reviewed
    Springer/IEEE-proceedings (zoals bij Antoniadis et al. 2023, ondertussen
    gepubliceerd in Lecture Notes in Computer Science). Zodra iets als peer
    reviewed geldt, wordt de naam van de primary_location-bron als venue getoond,
    ongeacht het exacte source-"type"-label.
    """
    is_peer_reviewed = work.get("type") in PEER_REVIEWED_WORK_TYPES

    primary_source = ((work.get("primary_location") or {}).get("source")) or {}
    if primary_source.get("type") in PEER_REVIEWED_SOURCE_TYPES:
        is_peer_reviewed = True

    venue = primary_source.get("display_name") if is_peer_reviewed else None

    if not venue:
        for loc in work.get("locations", []) or []:
            source = loc.get("source") or {}
            if source.get("type") in PEER_REVIEWED_SOURCE_TYPES and source.get("display_name"):
                is_peer_reviewed = True
                venue = source.get("display_name")
                break

    return venue, is_peer_reviewed


def _empty_result(status: str) -> dict:
    return {
        "status": status,
        "venue": None,
        "publication_types": None,
        "is_likely_peer_reviewed": None,
        "openalex_id": None,
    }


def check_publication_status(title: str, authors: list[str] | None = None, year=None) -> dict:
    """
    Bepaalt via OpenAlex of een paper (gevonden via arXiv) ondertussen peer
    reviewed gepubliceerd is. Geeft ALTIJD een dict terug, ook bij falen (status
    "fout"/"niet_gevonden") — dit is een verrijking van de literatuurstudie, geen
    harde vereiste, en mag de rest van de pipeline dus nooit laten crashen.

    authors/year zijn optioneel maar sterk aangeraden: zie _is_same_paper() voor
    waarom titel-gelijkenis alleen niet volstaat om twee papers te matchen.
    """
    candidates = _fetch_openalex_candidates(title)
    if not candidates:
        return _empty_result("niet_gevonden")

    for candidate in candidates:
        candidate_title = candidate.get("title") or candidate.get("display_name") or ""
        if not candidate_title:
            continue
        if not _is_same_paper(title, authors, year, candidate):
            continue

        venue, is_peer_reviewed = _extract_venue(candidate)

        return {
            "status": "gevonden",
            "venue": venue,
            "publication_types": [candidate.get("type")] if candidate.get("type") else None,
            "is_likely_peer_reviewed": is_peer_reviewed,
            "openalex_id": candidate.get("id"),
        }

    return _empty_result("niet_gevonden")


# ---------------------------------------------------------
# Test
# ---------------------------------------------------------

if __name__ == "__main__":
    test_cases = [
        # (titel, auteurs, jaar) -- laatste twee testen bewust de valkuil van
        # titel-gelijkenis-zonder-auteurscontrole (zie _is_same_paper()):
        ("Deep Residual Learning for Image Recognition", ["Kaiming He", "Xiangyu Zhang"], 2016),
        ("Online Graph Coloring with Predictions", ["Antonios Antoniadis"], 2023),
        ("Vertex Ordering Algorithms for Graph Coloring Problem", ["Arda Asik"], 2020),
    ]
    for title, authors, year in test_cases:
        print("=" * 80)
        print("Titel:", title)
        result = check_publication_status(title, authors=authors, year=year)
        print(json.dumps(result, indent=2, ensure_ascii=False))
