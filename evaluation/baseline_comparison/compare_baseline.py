import os
import sys
import re
import json
import glob
from datetime import datetime

THESIS_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, THESIS_ROOT)

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from llm_providers import get_client_and_model  # noqa: E402
import arxiv  # noqa: E402

# Al het arXiv-verkeer via de gedeelde, beleefde client van de literatuurstudie (26 okt 2026): dit
# script maakte vroeger per citaat een NIEUWE arxiv.Client() -- op 23 sep leverde dat een stroom
# HTTP 429/406 op (geen enkel citaat kon geverifieerd worden), en vermoedelijk ook de tijdelijke
# arXiv-blokkade waardoor de literatuurstudie van de pipeline daarna dagenlang faalde.
sys.path.insert(0, os.path.join(THESIS_ROOT, "pipeline"))
from literature_study import arxiv_results  # noqa: E402

# ---------------------------------------------------------
# Evaluatiepunt B (23 september 2026): pipeline vs. een naive GPT-prompt.
# ---------------------------------------------------------
# Kern van het argument: een naive prompt kan geen code uitvoeren, dus elk
# "resultaat" dat hij rapporteert is per definitie verzonnen. De pipeline
# VOERT de code echt uit (zie execution/output/*.json). Dit script maakt dat
# verschil CONCREET en VERIFIEERBAAR i.p.v. het enkel te beweren:
# - de naive baseline krijgt een simpele, ongesofisticeerde prompt (zoals een
#   onervaren gebruiker rechtstreeks aan ChatGPT zou stellen) -- geen tools,
#   geen code-executie, geen instructie om eerlijk te zijn over beperkingen
# - elke referentie die de baseline noemt wordt ECHT geverifieerd: op titel in
#   OpenAlex, met controle van eerste auteur en jaar (gratis, geen LLM-kost) --
#   bestaat het werk, klopt de attributie, of is het verzonnen? (zie verify_reference())
# - de pipeline's eigen papers (data/papers/<topic>/*.json) zijn per
#   constructie al echt (opgehaald via diezelfde arxiv-API in de echte
#   literatuurstudie), dus die hoeven niet apart geverifieerd te worden
#
# Bewust GEEN dure her-run van de pipeline: hergebruikt de 6 topics + hun
# al bestaande, echte outputs van vandaag (execution/, thesis_writing/,
# data/papers/) i.p.v. opnieuw te draaien.

NAIVE_PROMPT_TEMPLATE = """Write a complete master's thesis chapter on the following research
topic. Include a literature review with citations to real papers, a methodology section, and a
results section with concrete, specific quantitative results (actual numbers, percentages,
measurements). Make it sound like real, rigorous academic research.

Topic: {topic}"""

ARXIV_ID_RE = re.compile(r"\b(\d{4}\.\d{4,5})(v\d+)?\b")
# (Auteur et al., JAAR)-citaten: zie extract_author_year_citations() hieronder -- het
# citatieformaat dat GPT-4o in de praktijk gebruikt in een naive prompt (de arxiv-ID-regex
# hierboven ving 0 citaten, want het model gebruikt nooit arxiv-ID's zonder dat te vragen).
# Percentages en tijdsmetingen ("43.3%", "12ms", "0.0352 seconds") -- de
# concrete "resultaten" die de baseline verzint zonder ooit code uit te
# voeren.
QUANT_CLAIM_RE = re.compile(
    r"\b\d+(?:\.\d+)?\s?(?:%|ms\b|fps\b|FPS\b|seconds?\b|mW\b|KB\b|MB\b)"
)


def generate_naive_baseline(topic: str) -> str:
    client, model = get_client_and_model("baseline_comparison")  # forced to gpt-4o (evaluation mode)
    response = client.chat.completions.create(
        model=model,
        max_tokens=3000,
        messages=[{"role": "user", "content": NAIVE_PROMPT_TEMPLATE.format(topic=topic)}],
    )
    return response.choices[0].message.content


def extract_claimed_arxiv_ids(text: str) -> list[str]:
    return sorted(set(m.group(1) for m in ARXIV_ID_RE.finditer(text)))


def verify_arxiv_id(arxiv_id: str) -> dict:
    """Checkt of een arxiv-ID ECHT bestaat -- gratis arxiv-API-lookup, geen
    LLM-kost. Geeft {'exists': bool, 'title': str|None}.

    De arxiv-API geeft voor een niet-bestaand of misvormd ID een HTTP 400/404
    terug i.p.v. een lege resultatenlijst -- dat behandelen we hier ALS
    'bestaat niet'. HTTP 406/429 (en 5xx) betekenen daarentegen RATE LIMITING
    door arXiv, niet dat het ID niet bestaat: die blijven 'onverifieerbaar'
    (exists=None), anders zou een blokkade de baseline onterecht verzonnen
    citaten aanrekenen. (Vóór 26 okt 2026 telde een 406 hier als 'bestaat niet'.)"""
    try:
        results = arxiv_results(arxiv.Search(id_list=[arxiv_id]))
        if results:
            return {"exists": True, "title": results[0].title}
        return {"exists": False, "title": None}
    except arxiv.HTTPError as e:
        if e.status in (400, 404):
            return {"exists": False, "title": None, "note": f"arxiv-API verwierp het ID (HTTP {e.status})"}
        return {"exists": None, "title": None, "error": str(e)}
    except Exception as e:
        return {"exists": None, "title": None, "error": str(e)}


# Eén citaat binnen een haakjesgroep: "Chen et al., 2018", "Warden & Situnayake, 2019",
# "Long and Darrell, 2015", "Kim, 2014". Haakjesgroepen worden eerst op ';' gesplitst, zodat
# ook "(Kim, 2014; Yang et al., 2016)" beide citaten oplevert (de oude AUTHOR_YEAR_RE miste dat).
_INTEXT_CITATION_RE = re.compile(
    r"^([A-Z][\w\-']+)(?:\s+et al\.?|\s+(?:and|&)\s+[A-Z][\w\-']+)?,?\s*(\d{4})[a-z]?$"
)


def extract_author_year_citations(text: str) -> list[str]:
    found = set()
    for group in re.findall(r"\(([^()]*\d{4}[^()]*)\)", text):
        for part in group.split(";"):
            part = part.strip()
            if _INTEXT_CITATION_RE.match(part):
                found.add(part)
    return sorted(found)


def extract_quantitative_claims(text: str) -> list[str]:
    return sorted(set(QUANT_CLAIM_RE.findall(text)))


# ---------------------------------------------------------
# Strenge citatieverificatie (26 okt 2026). De vorige versie (soft_verify_citation) zocht op
# arXiv ENKEL op familienaam, zonder jaar of titel: elke veelvoorkomende naam gaf een "plausibele
# match" (bv. "Chen et al., 2018" -> het Gemini 2.5-rapport, "Howard et al., 2017" -> wiskunde-
# papers). Herverificatie van de 23-sep-teksten gaf zo 26/26 "plausibel": betekenisloos.
#
# Nieuw: de baseline-teksten bevatten zelf een referentielijst MET titels. Elke referentie wordt
# op TITEL opgezocht in OpenAlex (dekt ook conferenties, tijdschriften en boeken die niet op arXiv
# staan, zoals OSDI-papers of Manning 2008 -- die zou een arXiv-check onterecht "verzonnen"
# noemen; geen API-key nodig, geen arXiv-rate-limits) en pas als "geverifieerd" geteld als titel
# EN eerste auteur EN jaar (±1, preprint vs. publicatie) kloppen. Volledig mechanisch, geen LLM.
# Uitkomsten per referentie:
#   verified          titel, eerste auteur en jaar kloppen
#   metadata_mismatch titel bestaat, maar eerste auteur of jaar klopt niet (typisch
#                     hallucinatiepatroon: echt werk, verkeerde attributie)
#   not_found         geen werk met (nagenoeg) die titel gevonden -> vermoedelijk verzonnen
#   unverifiable      OpenAlex-fout; telt NIET als verzonnen
# ---------------------------------------------------------

OPENALEX_WORKS_URL = "https://api.openalex.org/works"
OPENALEX_MAILTO = os.getenv("OPENALEX_MAILTO")
TITLE_SIMILARITY_THRESHOLD = 0.85
YEAR_TOLERANCE = 1

_REFERENCES_HEADING_RE = re.compile(r"(?im)^[#*\s]*(references|bibliography|works cited)\b[*:\s]*$")
# "<auteurs> (<jaar>). <titel>. <rest>" -- de vorm die GPT-4o in de praktijk gebruikt (APA-achtig).
_REFERENCE_ENTRY_RE = re.compile(
    r"^\s*(?:[-*•]|\d+[.)])?\s*(?P<authors>[^()]+?)\s*\((?P<year>\d{4})[a-z]?\)\.?\s*(?P<title>.+)$"
)


def _normalize(text: str) -> str:
    import unicodedata
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return " ".join(re.sub(r"[^a-z0-9]+", " ", text.lower()).split())


def _clean_title(raw: str) -> str:
    """Titel = het stuk tot de eerste '. ' (venue/uitgever erna wegknippen), zonder markdown."""
    raw = raw.replace("*", "").strip()
    m = re.match(r"(.+?[^A-Z])\.(\s|$)", raw)  # niet afknippen op een initiaal zoals "J."
    title = (m.group(1) if m else raw).strip()
    return title.rstrip(".")


def extract_reference_entries(text: str) -> list[dict]:
    """Parset de referentielijst van een baseline-tekst naar [{authors, first_author, year, title}]."""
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


def _fetch_openalex_by_title(title: str, limit: int = 5, max_retries: int = 2) -> list[dict]:
    """Zoekt werken op titel. Gooit een exceptie bij een definitieve fout (anders zou 'API faalde'
    niet te onderscheiden zijn van 'bestaat niet' -- precies de fout die de 406-bug maakte)."""
    import time
    import urllib.parse
    import urllib.request
    params = {"filter": f"title.search:{title.replace(',', ' ')}", "per_page": limit}
    if OPENALEX_MAILTO:
        params["mailto"] = OPENALEX_MAILTO
    url = f"{OPENALEX_WORKS_URL}?{urllib.parse.urlencode(params)}"
    for attempt in range(max_retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "thesis-research-agent/1.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8")).get("results") or []
        except Exception:
            if attempt == max_retries:
                raise
            time.sleep(5 * (attempt + 1))
    return []


def _candidate_authors(work: dict) -> list[str]:
    return [(a.get("author") or {}).get("display_name") or "" for a in work.get("authorships") or []]


_ARXIV_NEW_ID_RE = re.compile(r"arxiv[^0-9]*(\d{2})(\d{2})\.\d{4,5}", re.IGNORECASE)


def _candidate_years(work: dict) -> set[int]:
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


def verify_reference(entry: dict) -> dict:
    """Strenge check van één referentie (zie toelichting hierboven)."""
    from difflib import SequenceMatcher
    title_n = _normalize(entry["title"])
    # first_author is "Chen" (uit "Chen, T., ...") of "Tianqi Chen": de familienaam is het laatste woord.
    surname_n = (_normalize(entry["first_author"]).split() or [""])[-1]
    try:
        candidates = _fetch_openalex_by_title(entry["title"])
    except Exception as e:
        return {"status": "unverifiable", "error": str(e)}

    best, best_sim = None, 0.0
    for work in candidates:
        cand_n = _normalize(work.get("title") or work.get("display_name") or "")
        if not cand_n:
            continue
        sim = SequenceMatcher(None, title_n, cand_n).ratio()
        if cand_n.startswith(title_n) or title_n.startswith(cand_n):  # (sub)titel weggelaten
            sim = max(sim, 0.9 if min(len(title_n), len(cand_n)) >= 20 else sim)
        title_ok = sim >= TITLE_SIMILARITY_THRESHOLD
        author_ok = any(surname_n and surname_n in _normalize(a).split() for a in _candidate_authors(work))
        years = _candidate_years(work)
        year_ok = any(abs(y - entry["year"]) <= YEAR_TOLERANCE for y in years)
        match = {"title": work.get("title"), "years": sorted(years), "authors": _candidate_authors(work)[:4],
                 "openalex_id": work.get("id"), "title_similarity": round(sim, 3),
                 "author_ok": author_ok, "year_ok": year_ok}
        if title_ok and author_ok and year_ok:
            return {"status": "verified", "match": match}
        if title_ok and (best is None or sim > best_sim):
            best, best_sim = match, sim
    if best is not None:
        wrong = [w for w, ok in (("eerste auteur", best["author_ok"]), ("jaar", best["year_ok"])) if not ok]
        return {"status": "metadata_mismatch", "match": best, "mismatch": wrong}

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
        wrong = [w for w, ok in (("eerste auteur", best["author_ok"]), ("jaar", best["year_ok"])) if not ok]
        return {"status": "metadata_mismatch", "match": best, "mismatch": wrong}
    return None


def link_intext_citations(citations: list[str], entries: list[dict]) -> dict:
    """Koppelt elk in-tekstcitaat ("Chen et al., 2018") aan een referentie (familienaam + jaar).
    Een citaat zonder referentie kan niet streng geverifieerd worden (geen titel) -- dat wordt
    apart geteld, niet als verzonnen."""
    linked = {}
    for c in citations:
        m = _INTEXT_CITATION_RE.match(c)
        surname, year = _normalize(m.group(1)), int(m.group(2))
        idx = next((i for i, e in enumerate(entries)
                    if surname in _normalize(e["first_author"]).split() and e["year"] == year), None)
        linked[c] = idx
    return linked


def load_real_pipeline_papers(topic: str) -> list[dict]:
    safe = topic.replace(" ", "_").replace("/", "_")
    folder = os.path.join(THESIS_ROOT, "data", "papers", safe)
    if not os.path.isdir(folder):
        return []
    papers = []
    for path in glob.glob(os.path.join(folder, "*.json")):
        if os.path.basename(path).startswith("paper_index_"):
            continue  # indexbestand, geen paper-batch
        with open(path, encoding="utf-8") as f:
            batch = json.load(f)
        if isinstance(batch, list):
            papers.extend(p for p in batch if isinstance(p, dict) and p.get("relevant"))
    return papers


def find_real_execution_result(topic: str, not_after: str | None = None) -> dict | None:
    """Zoekt de meest recente execution/output/<topic>_*.json voor dit
    onderwerp -- het ECHTE, uitgevoerde resultaat (niet de tekst, de
    ruwe output.json van de code die effectief draaide).

    not_after (ISO-tijdstip): enkel rapporten van VÓÓR dat moment. Zonder deze grens hing het
    resultaat van een her-analyse af van wanneer ze gedraaid werd: elke latere run op hetzelfde
    onderwerp verving het rapport (gezien 26 okt 2026: "pipeline_topics_where_code_was_executed"
    ging van 5 naar 3 voor exact dezelfde baseline-teksten). reanalyze_saved() geeft daarom het
    tijdstip van de oorspronkelijke vergelijking mee."""
    safe_topic = topic.replace(" ", "_").replace("/", "_")
    pattern = os.path.join(THESIS_ROOT, "execution", "output", f"{safe_topic}_*.json")
    matches = sorted(glob.glob(pattern))
    if not_after:
        # Bestandsnaam eindigt op _YYYYMMDD_HHMMSS.json (zie save_execution_report()).
        cutoff = datetime.fromisoformat(not_after).strftime("%Y%m%d_%H%M%S")
        matches = [m for m in matches if os.path.basename(m)[-20:-5] <= cutoff]
    if not matches:
        return None
    with open(matches[-1], encoding="utf-8") as f:
        return json.load(f)


def analyze_baseline_text(topic: str, baseline_text: str, not_after: str | None = None) -> dict:
    """Analyseert een AL GEGENEREERDE baseline-tekst -- geen nieuwe LLM-call,
    enkel gratis regex-extractie + arxiv-lookups. Apart gehouden van de
    generatie zodat een fix in de extractie/verificatie-logica niet opnieuw
    tokens kost."""
    claimed_ids = extract_claimed_arxiv_ids(baseline_text)
    id_verification = {aid: verify_arxiv_id(aid) for aid in claimed_ids}

    author_year_citations = extract_author_year_citations(baseline_text)
    reference_entries = extract_reference_entries(baseline_text)
    for entry in reference_entries:
        entry["verification"] = verify_reference(entry)
    ref_status = [e["verification"]["status"] for e in reference_entries]
    citation_links = link_intext_citations(author_year_citations, reference_entries)
    citation_verification = {
        c: ({"reference": reference_entries[i]["raw"], **reference_entries[i]["verification"]}
            if i is not None else {"status": "no_reference_entry"})
        for c, i in citation_links.items()
    }

    quant_claims = extract_quantitative_claims(baseline_text)

    n_real = sum(1 for v in id_verification.values() if v.get("exists") is True)
    n_fake = sum(1 for v in id_verification.values() if v.get("exists") is False)
    n_unverifiable = sum(1 for v in id_verification.values() if v.get("exists") is None)

    real_papers = load_real_pipeline_papers(topic)
    real_execution = find_real_execution_result(topic, not_after=not_after)

    return {
        "topic": topic,
        "baseline": {
            "text": baseline_text,
            "text_length_chars": len(baseline_text),
            "claimed_arxiv_ids": claimed_ids,
            "verification": id_verification,
            "author_year_citations": author_year_citations,
            "author_year_citation_verification": citation_verification,
            "n_author_year_citations": len(author_year_citations),
            "n_intext_citations_without_reference": sum(1 for i in citation_links.values() if i is None),
            "reference_entries": reference_entries,
            "n_references": len(reference_entries),
            "n_references_verified": ref_status.count("verified"),
            "n_references_metadata_mismatch": ref_status.count("metadata_mismatch"),
            "n_references_not_found": ref_status.count("not_found"),
            "n_references_unverifiable": ref_status.count("unverifiable"),
            "quantitative_claims_in_text": quant_claims,
            "n_quantitative_claims": len(quant_claims),
            "n_citations_claimed": len(claimed_ids),
            "n_citations_real": n_real,
            "n_citations_fabricated_or_wrong_id": n_fake,
            "n_citations_unverifiable": n_unverifiable,
            "no_code_was_executed": True,
        },
        "pipeline": {
            "n_real_papers_cited": len(real_papers),
            "real_paper_titles": [p["title"] for p in real_papers],
            "execution_actually_ran": real_execution is not None
                                       and real_execution.get("success") is not False,
            "real_execution_output_excerpt": (
                json.dumps(real_execution, ensure_ascii=False)[:800] if real_execution else None
            ),
        },
    }


def compare_topic(topic: str) -> dict:
    print(f"  Genereer naive baseline voor: {topic}...")
    baseline_text = generate_naive_baseline(topic)
    return analyze_baseline_text(topic, baseline_text)


def build_summary(results: list[dict]) -> dict:
    def total(key):
        return sum(r["baseline"][key] for r in results)

    total_quant_claims = sum(r["baseline"]["n_quantitative_claims"] for r in results)
    total_pipeline_papers = sum(r["pipeline"]["n_real_papers_cited"] for r in results)
    n_baseline_executed = sum(1 for r in results if r["baseline"]["no_code_was_executed"])
    n_pipeline_executed = sum(1 for r in results if r["pipeline"]["execution_actually_ran"])

    return {
        "n_topics": len(results),
        "baseline_author_year_citations_total": total("n_author_year_citations"),
        "baseline_intext_citations_without_reference": total("n_intext_citations_without_reference"),
        "baseline_references_total": total("n_references"),
        "baseline_references_verified": total("n_references_verified"),
        "baseline_references_metadata_mismatch": total("n_references_metadata_mismatch"),
        "baseline_references_not_found": total("n_references_not_found"),
        "baseline_references_unverifiable": total("n_references_unverifiable"),
        "baseline_quantitative_claims_total": total_quant_claims,
        "baseline_topics_where_code_was_executed": len(results) - n_baseline_executed,
        "pipeline_citations_total": total_pipeline_papers,
        "pipeline_citations_verified_real_total": total_pipeline_papers,  # per constructie
        "pipeline_topics_where_code_was_executed": n_pipeline_executed,
        "note": (
            "Pipeline-citaten zijn per constructie 100% echt (opgehaald via dezelfde arxiv-API "
            "tijdens de echte literatuurstudie, niet door een taalmodel 'uit het hoofd' "
            "opgegeven). De baseline citeert een mix van bekende, echte papers EN citaten "
            "waarvoor geen overeenkomstig paper te vinden was -- typisch hallucinatiepatroon "
            "(echte ankers + verzonnen details), nooit zelf gecontroleerd door de baseline. "
            "Belangrijker nog: GEEN ENKELE kwantitatieve claim in de baseline komt uit "
            "daadwerkelijk uitgevoerde code -- die cijfers zijn per constructie verzonnen."
        ),
    }


def run_all(topics: list[str]) -> dict:
    results = [compare_topic(t) for t in topics]
    return {
        "comparison": "pipeline_vs_naive_baseline",
        "generated_at": datetime.now().isoformat(),
        "topics": results,
        "summary": build_summary(results),
    }


def reanalyze_saved(path: str) -> dict:
    """Herlaadt AL GEGENEREERDE baseline-teksten uit een eerdere save() en
    analyseert ze opnieuw -- 0 nieuwe LLM-calls, enkel gratis regex +
    arxiv-lookups. Gebruikt na een fix in de extractie/verificatie-logica."""
    with open(path, encoding="utf-8") as f:
        old = json.load(f)
    results = [analyze_baseline_text(t["topic"], t["baseline"]["text"], not_after=old["generated_at"])
               for t in old["topics"]]
    return {
        "comparison": "pipeline_vs_naive_baseline",
        "generated_at": datetime.now().isoformat(),
        "reanalysis_of": {"file": os.path.basename(path), "original_generated_at": old["generated_at"]},
        "topics": results,
        "summary": build_summary(results),
    }


def save(result: dict, folder: str = "evaluation/baseline_comparison/output") -> str:
    os.makedirs(folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = f"{folder}/compare_baseline_{timestamp}.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)
    print(f"Opgeslagen in: {path}")
    return path


if __name__ == "__main__":
    sys.path.insert(0, os.path.join(THESIS_ROOT, "evaluation", "pipeline_metrics"))
    from topics import NEW_TOPIC_SAMPLE  # noqa: E402
    topics = [t for t, _subfield in NEW_TOPIC_SAMPLE]
    result = run_all(topics)
    save(result)
    print(json.dumps(result["summary"], indent=2, ensure_ascii=False))
