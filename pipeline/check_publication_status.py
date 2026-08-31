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

from literature_study import client  # hergebruik dezelfde OpenAI-client

# Semantic Scholar staat ZONDER API-key een gedeelde, publieke rate-limit toe
# (~1 request/seconde, gedeeld over ALLE anonieme gebruikers wereldwijd — in de
# praktijk vaak al uitgeput). Met een gratis aan te vragen key (zie
# https://www.semanticscholar.org/product/api#api-key) ligt dat veel hoger.
# Optioneel: als SEMANTIC_SCHOLAR_API_KEY in .env staat, wordt die gebruikt --
# zonder key werkt deze module nog steeds, maar minder betrouwbaar.
SEMANTIC_SCHOLAR_API_KEY = os.getenv("SEMANTIC_SCHOLAR_API_KEY")

# ---------------------------------------------------------
# Waarom dit een APARTE, TWEEDE databron is (naast arXiv)
# ---------------------------------------------------------
# arXiv-preprints zijn NIET peer reviewed — een terechte opmerking van de
# promotoren. Deze module bevraagt Semantic Scholar (een onafhankelijke,
# gratis, publiek toegankelijke academische databank) om VOOR elk gevonden
# paper te bepalen of het ondertussen ergens peer reviewed gepubliceerd is
# (tijdschrift/conferentie), in plaats van enkel te vertrouwen op de
# arXiv-listing zelf. Dit is een FEITELIJKE, API-gebaseerde check — het
# taalmodel wordt enkel gebruikt om te bevestigen dat een gevonden kandidaat
# ook echt hetzelfde paper is (titels matchen niet altijd exact tussen
# bronnen, bv. door een lichte herformulering of ondertitel).

SEMANTIC_SCHOLAR_SEARCH_URL = "https://api.semanticscholar.org/graph/v1/paper/search"
FIELDS = "title,venue,year,publicationTypes,externalIds"
PEER_REVIEWED_TYPES = {"JournalArticle", "Conference", "Review", "Book", "BookSection"}


def _fetch_semantic_scholar_candidates(title: str, limit: int = 3, max_retries: int = 2) -> list[dict]:
    params = urllib.parse.urlencode({"query": title, "limit": limit, "fields": FIELDS})
    url = f"{SEMANTIC_SCHOLAR_SEARCH_URL}?{params}"

    headers = {"User-Agent": "thesis-research-agent/1.0"}
    if SEMANTIC_SCHOLAR_API_KEY:
        headers["x-api-key"] = SEMANTIC_SCHOLAR_API_KEY

    for attempt in range(max_retries + 1):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                return data.get("data", []) or []
        except (HTTPError, URLError, TimeoutError, json.JSONDecodeError) as e:
            # Zonder API-key is 429 (gedeelde rate-limit, zie hierboven) de
            # meest voorkomende fout, en die wachtte langer verdienen dan een
            # gewone transiënte fout, anders blijft de gedeelde pool net zo
            # uitgeput bij de volgende poging.
            if attempt < max_retries:
                wait = 15 * (attempt + 1) if isinstance(e, HTTPError) and e.code == 429 else 5 * (attempt + 1)
                print(f"    Semantic Scholar-opzoeking mislukt ({e}), probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                print(f"    Semantic Scholar-opzoeking definitief mislukt ({e}), publicatiestatus blijft onbekend.")
                return []
    return []


def _is_same_paper(original_title: str, candidate_title: str, model: str = "gpt-4o") -> bool:
    """Snelle, goedkope check (zelfde stijl als _is_relevant_dataset() in
    execution/resolve_dataset.py): een exacte string-match zou vals-negatief
    geven bij kleine verschillen tussen bronnen, en een té losse match zou een
    ander paper aan de verkeerde titel koppelen."""
    prompt = f"""Titel 1 (van arXiv): {original_title}
Titel 2 (van Semantic Scholar): {candidate_title}

Zijn dit hoogstwaarschijnlijk HETZELFDE paper (kleine verschillen in bewoording/
ondertitel zijn oké, een ander onderwerp is dat niet)? Antwoord met exact één
woord: JA of NEE."""
    response = client.chat.completions.create(
        model=model, max_tokens=5,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content.strip().upper().startswith("JA")


def _empty_result(status: str) -> dict:
    return {
        "status": status,
        "venue": None,
        "publication_types": None,
        "is_likely_peer_reviewed": None,
        "semantic_scholar_id": None,
    }


def check_publication_status(title: str) -> dict:
    """
    Bepaalt via Semantic Scholar of een paper (gevonden via arXiv) ondertussen
    peer reviewed gepubliceerd is. Geeft ALTIJD een dict terug, ook bij falen
    (status "fout"/"niet_gevonden") — dit is een verrijking van de
    literatuurstudie, geen harde vereiste, en mag de rest van de pipeline dus
    nooit laten crashen.
    """
    candidates = _fetch_semantic_scholar_candidates(title)
    if not candidates:
        return _empty_result("niet_gevonden")

    for candidate in candidates:
        candidate_title = candidate.get("title") or ""
        if not candidate_title:
            continue
        if not _is_same_paper(title, candidate_title):
            continue

        venue = candidate.get("venue") or None
        pub_types = candidate.get("publicationTypes") or None
        is_peer_reviewed = bool(venue) or bool(pub_types and set(pub_types) & PEER_REVIEWED_TYPES)

        return {
            "status": "gevonden",
            "venue": venue,
            "publication_types": pub_types,
            "is_likely_peer_reviewed": is_peer_reviewed,
            "semantic_scholar_id": candidate.get("paperId"),
        }

    return _empty_result("niet_gevonden")


# ---------------------------------------------------------
# Test
# ---------------------------------------------------------

if __name__ == "__main__":
    test_titles = [
        "Attention Is All You Need",                # bekend, peer reviewed (NeurIPS 2017)
        "Online Graph Coloring with Predictions",    # arXiv-preprint uit onze eigen demo-run
    ]
    for t in test_titles:
        print("=" * 80)
        print("Titel:", t)
        result = check_publication_status(t)
        print(json.dumps(result, indent=2, ensure_ascii=False))
