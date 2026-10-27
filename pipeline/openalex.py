"""
Gedeelde, DETERMINISTISCHE OpenAlex-hulpfuncties (26 okt 2026).

OpenAlex is een open bibliografische databank (geen API-key nodig) die naast arXiv-preprints ook
peer-reviewed tijdschrift-, conferentie- en boekpublicaties kent, met citatieaantallen. Deze module
wordt gebruikt door:
  - de literatuurstudie (pipeline/run_chapter_pipeline.py): extra kandidaat-papers zoeken, en de
    publicatiestatus + citaties van arXiv-papers opzoeken;
  - pipeline/check_publication_status.py;
  - de baseline-vergelijking (evaluation/baseline_comparison/compare_baseline.py): referenties
    verifiëren.

Twee papers worden als HETZELFDE werk beschouwd als titel (>= 85% gelijk), eerste auteur
(familienaam) en jaar (binnen een tolerantie) kloppen -- zonder taalmodel. Titel alleen volstaat
niet: "Vertex Ordering Algorithms for Graph Coloring Problem" (Asik et al., 2020) leek op een ouder
paper van andere auteurs over hetzelfde thema. Netwerkfouten worden doorgegeven als exceptie, nooit
stil als "niet gevonden": "API faalde" mag niet verward worden met "bestaat niet".
"""
import json
import os
import re
import time
import unicodedata
import urllib.parse
import urllib.request
from difflib import SequenceMatcher

from dotenv import load_dotenv

load_dotenv()

OPENALEX_WORKS_URL = "https://api.openalex.org/works"
# Optioneel: een e-mailadres in de "polite pool" geeft hogere rate-limits. Enkel uit .env, niet hardcoded.
OPENALEX_MAILTO = os.getenv("OPENALEX_MAILTO")
TITLE_SIMILARITY_THRESHOLD = 0.85

PEER_REVIEWED_WORK_TYPES = {"article", "proceedings-article", "conference-paper", "book-chapter", "review",
                            "monograph", "book"}
PEER_REVIEWED_SOURCE_TYPES = {"journal", "conference"}

_ARXIV_NEW_ID_RE = re.compile(r"arxiv[^0-9]*(\d{2})(\d{2})\.\d{4,5}", re.IGNORECASE)
_ARXIV_ID_RE = re.compile(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})", re.IGNORECASE)


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKD", text or "").encode("ascii", "ignore").decode()
    return " ".join(re.sub(r"[^a-z0-9]+", " ", text.lower()).split())


# Limieten van OpenAlex (2026): een DAGBUDGET (zonder key ~$0,10/dag, met een gratis API-key $1/dag =
# 10x) en een maximum aantal aanvragen per seconde (10 zonder key, 30 met). Beide geven HTTP 429; het
# dagbudget wordt pas om middernacht UTC hersteld (header X-RateLimit-Reset = seconden tot dan).
# Geschiedenis (26 okt 2026): eerst 31x 429 in één run (te snel na elkaar) -> tempo + backoff
# toegevoegd; daarna, met het dagbudget op, stuurde OpenAlex "wacht 29218 s" en de run wachtte braaf 8 uur.
# Nu: een korte 429 (per seconde) -> kort wachten en opnieuw; een OP DAGBUDGET (lange reset of 0
# resterend) -> OpenAlex tot de reset als onbeschikbaar markeren en METEEN een fout geven, zodat de
# pipeline zonder OpenAlex verder kan (arXiv-kandidaten, publicatiestatus "fout"/onbekend).
OPENALEX_API_KEY = os.getenv("OPENALEX_API_KEY")
MIN_INTERVAL = 0.05 if OPENALEX_API_KEY else 0.15
SHORT_BACKOFF = (2, 5, 15)          # voor een 429 op het per-seconde-maximum
MAX_WAIT_SECONDS = 60               # een langere opgelegde wachttijd = dagbudget op
_last_request = 0.0
_unavailable_until = 0.0


class OpenAlexUnavailable(RuntimeError):
    """Het dagbudget van OpenAlex is op; pas na de reset (middernacht UTC) weer beschikbaar."""


def _reset_seconds(headers) -> int | None:
    for name in ("X-RateLimit-Reset", "Retry-After"):
        value = headers.get(name) if headers else None
        if value and str(value).strip().isdigit():
            return int(str(value).strip())
    return None


def fetch_works(params: dict, max_retries: int = 2) -> list[dict]:
    """Eén /works-aanvraag. Gooit een exceptie bij een definitieve fout (OpenAlexUnavailable als het
    dagbudget op is)."""
    global _last_request, _unavailable_until
    import urllib.error
    if time.time() < _unavailable_until:
        raise OpenAlexUnavailable(f"dagbudget op, nog {int(_unavailable_until - time.time())} s tot de reset")
    params = dict(params)
    if OPENALEX_API_KEY:
        params["api_key"] = OPENALEX_API_KEY
    if OPENALEX_MAILTO:
        params["mailto"] = OPENALEX_MAILTO
    url = f"{OPENALEX_WORKS_URL}?{urllib.parse.urlencode(params)}"
    attempt, rate_limited = 0, 0
    while True:
        time.sleep(max(0.0, MIN_INTERVAL - (time.time() - _last_request)))
        _last_request = time.time()
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "thesis-research-agent/1.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8")).get("results") or []
        except urllib.error.HTTPError as e:
            if e.code == 429:
                reset = _reset_seconds(e.headers)
                remaining = (e.headers or {}).get("X-RateLimit-Remaining")
                budget_gone = (reset is not None and reset > MAX_WAIT_SECONDS) or str(remaining).strip() in ("0", "0.0")
                if budget_gone or rate_limited >= len(SHORT_BACKOFF):
                    _unavailable_until = time.time() + (reset if reset else 3600)
                    print(f"    OpenAlex: dagbudget op (reset over {reset if reset else '?'} s) -- verder ZONDER "
                          f"OpenAlex tot dan. Tip: zet een gratis OPENALEX_API_KEY in .env (10x zoveel budget).")
                    raise OpenAlexUnavailable("dagbudget op") from e
                wait = reset if reset else SHORT_BACKOFF[rate_limited]
                rate_limited += 1
                print(f"    OpenAlex: te veel aanvragen per seconde (429), wacht {wait}s...")
                time.sleep(wait)
                continue
            if attempt >= max_retries:
                raise
        except Exception:
            if attempt >= max_retries:
                raise
        attempt += 1
        time.sleep(5 * attempt)


def fetch_by_title(title: str, limit: int = 5) -> list[dict]:
    """Werken waarvan de titel op 'title' lijkt (OpenAlex' title.search-filter)."""
    return fetch_works({"filter": f"title.search:{title.replace(',', ' ')}", "per_page": limit})


# Enkel echte publicaties als kandidaat (27 okt 2026): in de run van 26 okt kwam een Zenodo-FIGUUR ("Figure 5.
# Data augmentation pipeline ...") als "betrouwbaar paper" in de literatuurstudie. OpenAlex' type-vocabulaire
# kent o.a. dataset, paratext, other, supplementary-materials, peer-review, erratum: die vallen weg.
PAPER_WORK_TYPES = ("article", "preprint", "review", "book-chapter")
_PAPER_FILTER = "type:" + "|".join(PAPER_WORK_TYPES)


def search_works(query: str, limit: int = 10) -> list[dict]:
    """Relevantie-zoekopdracht (titel + abstract + volledige tekst waar beschikbaar), enkel publicaties met
    een abstract: zonder abstract kan de relevantiecheck niets beoordelen."""
    return fetch_works({"search": query, "filter": f"has_abstract:true,{_PAPER_FILTER}", "per_page": limit})


def search_most_cited(query: str, limit: int = 5) -> list[dict]:
    """Dezelfde zoekopdracht, maar gesorteerd op aantal citaties: zo komen de standaardwerken van een
    deelgebied boven, die een relevantie-zoekopdracht tussen recente papers vaak mist (27 okt 2026)."""
    return fetch_works({"search": query, "filter": f"has_abstract:true,{_PAPER_FILTER}",
                        "sort": "cited_by_count:desc", "per_page": limit})


_NON_PAPER_TITLE = re.compile(r"^\s*(figure|fig\.|table|supplementary|supplemental|appendix|dataset|data from|"
                              r"additional file|video|poster|correction|erratum|retracted)\b", re.IGNORECASE)


def looks_like_non_paper(title: str, work_type: str | None = None) -> bool:
    """Figuur, tabel, dataset, bijlage, erratum, ... -- geen bruikbare bron voor een literatuurstudie."""
    if work_type and work_type not in PAPER_WORK_TYPES and work_type not in PEER_REVIEWED_WORK_TYPES:
        return True
    return bool(_NON_PAPER_TITLE.search(title or "")) or len(normalize(title).split()) < 3


def work_title(work: dict) -> str:
    return work.get("title") or work.get("display_name") or ""


def work_authors(work: dict) -> list[str]:
    return [(a.get("author") or {}).get("display_name") or "" for a in work.get("authorships") or []]


def work_years(work: dict) -> set[int]:
    """Aanvaardbare jaren voor een werk: publication_year, plus het jaar uit een arXiv-ID in de
    locaties (YYMM.NNNNN). Nodig omdat OpenAlex' publication_year soms fout is: "Attention Is All
    You Need" (arXiv 1706.03762) staat er als 2025. created_date wordt bewust NIET gebruikt: voor
    oudere papers is dat vaak de importdatum van de databank, wat foute jaren zou goedkeuren."""
    years = {work["publication_year"]} if work.get("publication_year") else set()
    for loc in work.get("locations") or []:
        m = _ARXIV_NEW_ID_RE.search(loc.get("landing_page_url") or "")
        if m and 1 <= int(m.group(2)) <= 12:
            years.add(2000 + int(m.group(1)))
    return years


def work_arxiv_id(work: dict) -> str | None:
    """Het arXiv-ID (bv. '1706.03762') als het werk een arXiv-locatie heeft."""
    for loc in work.get("locations") or []:
        for url in (loc.get("landing_page_url"), loc.get("pdf_url")):
            m = _ARXIV_ID_RE.search(url or "")
            if m:
                return m.group(1)
    return None


def work_pdf_url(work: dict) -> str | None:
    """Een open-access PDF-link: eerst arXiv (betrouwbaar downloadbaar), anders de beste OA-locatie."""
    arxiv_id = work_arxiv_id(work)
    if arxiv_id:
        return f"https://arxiv.org/pdf/{arxiv_id}"
    for loc in [work.get("best_oa_location") or {}] + (work.get("locations") or []):
        if loc.get("pdf_url"):
            return loc["pdf_url"]
    return None


def work_abstract(work: dict) -> str:
    """OpenAlex levert abstracts als 'inverted index' (woord -> posities); terug omzetten naar tekst."""
    inv = work.get("abstract_inverted_index") or {}
    positions = [(pos, word) for word, poss in inv.items() for pos in poss]
    return " ".join(word for _, word in sorted(positions))


def work_venue(work: dict) -> tuple[str | None, bool]:
    """(venue-naam, is_peer_reviewed). Steunt PRIMAIR op het work-"type" (betrouwbaarder dan het
    source-type, dat legitieme Springer/IEEE-proceedings soms als "book series" labelt). Claimt bij
    twijfel GEEN peer review -- de veilige kant om op te vergissen."""
    is_peer_reviewed = work.get("type") in PEER_REVIEWED_WORK_TYPES
    primary_source = ((work.get("primary_location") or {}).get("source")) or {}
    if primary_source.get("type") in PEER_REVIEWED_SOURCE_TYPES:
        is_peer_reviewed = True
    venue = primary_source.get("display_name") if is_peer_reviewed else None
    if not venue:
        for loc in work.get("locations") or []:
            source = loc.get("source") or {}
            if source.get("type") in PEER_REVIEWED_SOURCE_TYPES and source.get("display_name"):
                is_peer_reviewed, venue = True, source["display_name"]
                break
    return venue, is_peer_reviewed


def title_similarity(a: str, b: str) -> float:
    """Gelijkenis van twee titels (0-1), robuust voor een weggelaten (sub)titel."""
    a_n, b_n = normalize(a), normalize(b)
    if not a_n or not b_n:
        return 0.0
    sim = SequenceMatcher(None, a_n, b_n).ratio()
    if (b_n.startswith(a_n) or a_n.startswith(b_n)) and min(len(a_n), len(b_n)) >= 20:
        sim = max(sim, 0.9)
    return sim


def surname(name: str) -> str:
    """Familienaam uit "Chen" (al een familienaam, bv. uit "Chen, T., ...") of "Tianqi Chen"."""
    return (normalize(name).split() or [""])[-1]


def match_work(title: str, first_author_surname: str, year: int | None, works: list[dict],
               year_tolerance: int = 1) -> tuple[str | None, dict | None]:
    """Zoekt in 'works' hetzelfde werk als (titel, eerste auteur, jaar).
    Geeft ("verified", match) als alles klopt, ("metadata_mismatch", beste match) als enkel de titel
    klopt (auteur of jaar fout), of (None, None) als geen titel genoeg lijkt."""
    surname_n = normalize(first_author_surname)
    best, best_sim = None, 0.0
    for work in works:
        sim = title_similarity(title, work_title(work))
        if sim < TITLE_SIMILARITY_THRESHOLD:
            continue
        authors = work_authors(work)
        author_ok = any(surname_n and surname_n in normalize(a).split() for a in authors)
        years = work_years(work)
        year_ok = year is None or any(abs(y - year) <= year_tolerance for y in years)
        match = {"title": work_title(work), "years": sorted(years), "authors": authors[:4],
                 "openalex_id": work.get("id"), "title_similarity": round(sim, 3),
                 "author_ok": author_ok, "year_ok": year_ok, "work": work}
        if author_ok and year_ok:
            return "verified", match
        if best is None or sim > best_sim:
            best, best_sim = match, sim
    return ("metadata_mismatch", best) if best is not None else (None, None)


def mismatch_fields(match: dict) -> list[str]:
    return [w for w, ok in (("eerste auteur", match["author_ok"]), ("jaar", match["year_ok"])) if not ok]
