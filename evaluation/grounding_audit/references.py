"""Referenties van een thesis controleren voor de grounding audit (E1): de referentielijst inlezen en elke
referentie opzoeken in OpenAlex en, als ze daar niet staat, op arXiv. Volledig mechanisch, geen LLM.

Uitkomsten per referentie:
  verified           titel, eerste auteur en jaar (±1, preprint vs. publicatie) kloppen
  metadata_mismatch  de titel bestaat, maar de eerste auteur of het jaar klopt niet
  not_found          geen werk met (nagenoeg) die titel gevonden in beide bronnen
  unverifiable       een bron was onbereikbaar; telt NIET als niet-bestaand
"""
import os
import re
import sys

import arxiv

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
for _sub in ("", "literature"):
    _p = os.path.join(ROOT, _sub)
    if _p not in sys.path:
        sys.path.insert(0, _p)
# Zelfde beleefde arXiv-client en zelfde OpenAlex-matching als de literatuurstudie zelf.
from literature_study import arxiv_results  # noqa: E402
from openalex import (  # noqa: E402
    normalize as _normalize, fetch_by_title as _fetch_openalex_by_title, match_work, mismatch_fields,
    TITLE_SIMILARITY_THRESHOLD,
)

YEAR_TOLERANCE = 1

_REFERENCES_HEADING_RE = re.compile(r"(?im)^[#*\s]*(references|bibliography|works cited)\b[*:\s]*$")
# "<auteurs> (<jaar>). <titel>. <rest>" -- de vorm die GPT-4o in de praktijk gebruikt (APA-achtig).
_REFERENCE_ENTRY_RE = re.compile(
    r"^\s*(?:[-*•]|\d+[.)])?\s*(?P<authors>[^()]+?)\s*\((?P<year>\d{4})[a-z]?\)\.?\s*(?P<title>.+)$"
)


def _clean_title(raw: str) -> str:
    """Titel = het stuk tot de eerste '. ' (venue/uitgever erna wegknippen), zonder markdown."""
    raw = raw.replace("*", "").strip()
    m = re.match(r"(.+?[^A-Z])\.(\s|$)", raw)  # niet afknippen op een initiaal zoals "J."
    title = (m.group(1) if m else raw).strip()
    return title.rstrip(".")


def extract_reference_entries(text: str) -> list[dict]:
    """Parset de referentielijst van een tekst naar [{authors, first_author, year, title}]."""
    m = _REFERENCES_HEADING_RE.search(text)
    if not m:
        return []
    entries = []
    for line in text[m.end():].splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("#"):          # volgende sectie
            break
        e = _REFERENCE_ENTRY_RE.match(line.replace("**", ""))
        if not e:
            continue
        authors = e.group("authors").strip().rstrip(",")
        first_author = re.split(r"[,&]| and | et al", authors)[0].strip()
        entries.append({
            "raw": line,
            "authors": authors,
            "first_author": first_author,
            "year": int(e.group("year")),
            "title": _clean_title(e.group("title")),
        })
    return entries


def verify_reference(entry: dict) -> dict:
    """Strenge check van één referentie (zie toelichting hierboven)."""
    title_n = _normalize(entry["title"])
    # first_author is "Chen" (uit "Chen, T., ...") of "Tianqi Chen": de familienaam is het laatste woord.
    surname_n = (_normalize(entry["first_author"]).split() or [""])[-1]
    try:
        candidates = _fetch_openalex_by_title(entry["title"])
    except Exception as e:
        return {"status": "unverifiable", "error": str(e)}

    status, match = match_work(entry["title"], surname_n, entry["year"], candidates, year_tolerance=YEAR_TOLERANCE)
    if match is not None:
        match.pop("work", None)  # het volledige OpenAlex-record hoort niet in het rapport
    if status == "verified":
        return {"status": "verified", "match": match}
    if status == "metadata_mismatch":
        return {"status": "metadata_mismatch", "match": match, "mismatch": mismatch_fields(match)}

    # Tweede bron voor wat OpenAlex niet kent: OpenAlex mist sommige bekende arXiv-preprints (bv.
    # Warden 2018, "Speech Commands", arXiv 1804.03209 -- 0 resultaten). Enkel "not_found" als
    # OOK arXiv het niet heeft; is arXiv onbereikbaar, dan "unverifiable" (nooit gokken op verzonnen).
    try:
        arxiv_match = _verify_on_arxiv(entry, title_n, surname_n)
    except Exception as e:
        return {"status": "unverifiable", "error": f"niet in OpenAlex; arXiv-check mislukte: {e}"}
    if arxiv_match is not None:
        return arxiv_match
    return {"status": "not_found", "sources_checked": ["openalex", "arxiv"],
            "closest_titles": [w.get("title") for w in candidates[:3]]}


def _verify_on_arxiv(entry: dict, title_n: str, surname_n: str) -> dict | None:
    """Titelzoekopdracht op arXiv (via de gedeelde, beleefde client) met dezelfde criteria als
    hierboven. Geeft None als er geen werk met (nagenoeg) die titel is."""
    from difflib import SequenceMatcher
    results = arxiv_results(arxiv.Search(query=f'ti:"{title_n}"', max_results=5))
    best = None
    for r in results:
        cand_n = _normalize(r.title)
        sim = SequenceMatcher(None, title_n, cand_n).ratio()
        if sim < TITLE_SIMILARITY_THRESHOLD:
            continue
        authors = [a.name for a in r.authors]
        author_ok = any(surname_n and surname_n in _normalize(a).split() for a in authors)
        year_ok = abs(r.published.year - entry["year"]) <= YEAR_TOLERANCE
        match = {"title": r.title, "years": [r.published.year], "authors": authors[:4],
                 "arxiv_id": r.entry_id, "title_similarity": round(sim, 3),
                 "author_ok": author_ok, "year_ok": year_ok, "source": "arxiv"}
        if author_ok and year_ok:
            return {"status": "verified", "match": match}
        best = best or match
    if best is not None:
        return {"status": "metadata_mismatch", "match": best, "mismatch": mismatch_fields(best)}
    return None
