import os
import sys
import json

# Zie interpretation/interpret_results.py voor waarom dit nodig is: de Windows-
# console-encoding kan anders crashen op bepaalde Unicode-tekens in AI-tekst.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import openalex  # noqa: E402

# Sinds 26 okt 2026 GEEN taalmodel meer om te bevestigen dat een OpenAlex-kandidaat hetzelfde paper
# is: dezelfde deterministische regel als de baseline-vergelijking (titel + eerste auteur + jaar, zie
# openalex.match_work()). Goedkoper, reproduceerbaar, en even streng op het Asik/Matula-geval
# hieronder. Jaartolerantie hier ruimer (3 jaar): tussen een arXiv-preprint en de latere
# tijdschriftversie zit soms meer dan een jaar.
YEAR_TOLERANCE = 3

# ---------------------------------------------------------
# Waarom dit een APARTE, TWEEDE databron is (naast arXiv)
# ---------------------------------------------------------
# arXiv-preprints zijn NIET peer reviewed — een terechte opmerking van de
# promotoren. Deze module bevraagt OpenAlex (een onafhankelijke, gratis, volledig
# open academische databank -- geen API-key vereist, in tegenstelling tot
# Semantic Scholar, waarvoor een aangevraagde key nooit bevestigd raakte) om VOOR
# elk gevonden paper te bepalen of het ondertussen peer reviewed gepubliceerd is
# (tijdschrift/conferentie), i.p.v. enkel te vertrouwen op de arXiv-listing zelf.
#
# Titel-match ALLEEN is niet betrouwbaar genoeg gebleken: "Vertex Ordering
# Algorithms for Graph Coloring Problem" (Asik et al., 2020) werd door een
# titel-only check onterecht gelijkgesteld aan het compleet andere, oudere
# "Smallest-last ordering and clustering and graph coloring algorithms"
# (Matula & Beck, 1983). Daarom moeten ook eerste auteur en jaar kloppen.
#
# OpenAlex-datakwaliteit is niet perfect (zelfs een paper als "Attention Is All
# You Need" staat er soms als "preprint" geclassificeerd omdat de venue-koppeling
# ontbreekt) -- deze module claimt dus bewust GEEN peer review als het niet
# duidelijk uit de data blijkt, in plaats van te gokken. Dat is de veilige kant
# om op te vergissen, gegeven waarom deze check bestaat.


def _empty_result(status: str) -> dict:
    return {
        "status": status,
        "venue": None,
        "publication_types": None,
        "is_likely_peer_reviewed": None,
        "openalex_id": None,
        "cited_by_count": None,
    }


def publication_info_from_work(work: dict) -> dict:
    """Publicatiestatus rechtstreeks uit een (al gematcht) OpenAlex-werk."""
    venue, is_peer_reviewed = openalex.work_venue(work)
    return {
        "status": "gevonden",
        "venue": venue,
        "publication_types": [work.get("type")] if work.get("type") else None,
        "is_likely_peer_reviewed": is_peer_reviewed,
        "openalex_id": work.get("id"),
        "cited_by_count": work.get("cited_by_count"),
    }


def check_publication_status(title: str, authors: list[str] | None = None, year=None) -> dict:
    """
    Bepaalt via OpenAlex of een paper (gevonden via arXiv) ondertussen peer
    reviewed gepubliceerd is, en hoe vaak het geciteerd wordt. Geeft ALTIJD een
    dict terug, ook bij falen (status "fout"/"niet_gevonden") — dit is een
    verrijking van de literatuurstudie, geen harde vereiste, en mag de rest van de
    pipeline dus nooit laten crashen.
    """
    first_author = openalex.surname(authors[0]) if authors else ""
    try:
        candidates = openalex.fetch_by_title(title)
        status, match = openalex.match_work(title, first_author, year, candidates, YEAR_TOLERANCE)
        if status != "verified":
            # title.search mist soms een werk dat de bredere relevantie-zoekopdracht wel vindt.
            candidates = openalex.fetch_works({"search": title, "per_page": 5})
            status, match = openalex.match_work(title, first_author, year, candidates, YEAR_TOLERANCE)
    except Exception as e:
        print(f"    OpenAlex-opzoeking definitief mislukt ({e}), publicatiestatus blijft onbekend.")
        return _empty_result("fout")
    if status != "verified":
        return _empty_result("niet_gevonden")
    return publication_info_from_work(match["work"])


# ---------------------------------------------------------
# Test
# ---------------------------------------------------------

if __name__ == "__main__":
    test_cases = [
        # (titel, auteurs, jaar) -- de laatste test bewust de valkuil van
        # titel-gelijkenis-zonder-auteurscontrole (zie toelichting bovenaan):
        ("Deep Residual Learning for Image Recognition", ["Kaiming He", "Xiangyu Zhang"], 2016),
        ("Online Graph Coloring with Predictions", ["Antonios Antoniadis"], 2023),
        ("Vertex Ordering Algorithms for Graph Coloring Problem", ["Arda Asik"], 2020),
    ]
    for title, authors, year in test_cases:
        print("=" * 80)
        print("Titel:", title)
        result = check_publication_status(title, authors=authors, year=year)
        print(json.dumps(result, indent=2, ensure_ascii=False))
