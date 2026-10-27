import json
import math
import os
import sys
import time
from datetime import datetime

# Zie interpretation/interpret_results.py voor waarom dit nodig is: de Windows-
# console-encoding kan anders crashen op bepaalde Unicode-tekens in AI-tekst.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import openalex
from literature_study import (
    search_arxiv,
    save_results,
    candidate_from_arxiv,
    candidate_from_openalex,
    get_candidate_full_text,
    extract_with_verification,
    render_extraction,
    extraction_word_count,
    client_relevance,
    MODEL_RELEVANCE,
    _json_call,
    PaperCandidate,
)
from generate_outline import find_latest_outline, load_outline
from check_publication_status import check_publication_status

# ---------------------------------------------------------
# Versie 2 van het zoeken en selecteren (26 okt 2026) -- zie de toelichting bij "VERSIE 2" in
# literature_study.py. Kort: breed zoeken (meerdere zoekopdrachten, arXiv EN OpenAlex), elke
# kandidaat een relevantiescore 1-5 geven, en pas daarna streng selecteren. Vroeger: de top-4 van
# één arXiv-zoekopdracht, met een JA/NEE-check -- 9 papers in totaal en een leeg subonderwerp.
# ---------------------------------------------------------

ARXIV_PER_QUERY = 8              # kandidaten per zoekopdracht per bron
OPENALEX_PER_QUERY = 8
MAX_CANDIDATES_SCORED = 30       # bovengrens op het aantal relevantie-aanroepen per subonderwerp
RELEVANCE_MIN = 4                # score 1-5; enkel 4 en 5 komen in aanmerking
MIN_PAPERS_PER_SUBSECTION = 2    # minder -> eerst extra zoekopdrachten; nog steeds 0 -> subonderwerp vervalt
MOST_CITED_PER_SUBSECTION = 5    # extra kandidaten uit een op citaties gesorteerde OpenAlex-zoekopdracht


# ---------------------------------------------------------
# Standaardwerken (27 okt 2026): de outline stelt ze voor, OpenAlex verifieert ze
# ---------------------------------------------------------
# In de run van 26 okt ontbraken de standaardwerken van het onderwerp (AutoAugment, RandAugment, Cutout,
# Mixup, het overzichtsartikel van Shorten & Khoshgoftaar), terwijl experiment 3 Cutout en Mixup gebruikte.
# Een trefwoordzoekopdracht tussen recente papers vindt ze zelden. Een taalmodel kent ze wel, maar kan
# titels verzinnen: daarom telt een voorstel enkel als OpenAlex het op titel, eerste auteur en jaar vindt.

def verify_seminal_works(outline: dict) -> tuple[dict[int, list[PaperCandidate]], list[dict]]:
    """Geeft ({subonderwerp-order: [geverifieerde kandidaten]}, log per voorstel)."""
    by_order: dict[int, list[PaperCandidate]] = {}
    log = []
    for w in outline.get("seminal_works") or []:
        entry = {"title": w["title"], "first_author": w.get("first_author"), "year": w.get("year"),
                 "order": w.get("order")}
        try:
            year = int(w["year"]) if w.get("year") else None
            status, match = openalex.match_work(w["title"], openalex.surname(w.get("first_author") or ""), year,
                                                openalex.fetch_by_title(w["title"], limit=5))
        except Exception as e:  # OpenAlex onbereikbaar: voorstel valt weg, zoeken gaat gewoon door
            log.append({**entry, "status": "error", "error": str(e)})
            continue
        entry["status"] = status or "not_found"
        if status == "verified":
            cand = candidate_from_openalex(match["work"])
            entry["openalex_title"] = cand.title
            if openalex.looks_like_non_paper(cand.title, cand.work_type) or not (cand.abstract or cand.pdf_url):
                entry["status"] = "unusable"
            else:
                cand.seminal = True
                by_order.setdefault(w.get("order") or 1, []).append(cand)
        log.append(entry)
    verified = sum(e["status"] == "verified" for e in log)
    print(f"Standaardwerken: {len(log)} voorgesteld, {verified} geverifieerd in OpenAlex, "
          f"{sum(e['status'] == 'not_found' for e in log)} niet gevonden.")
    return by_order, log


class SubsectionSearchError(Exception):
    """Alle zoekopdrachten (arXiv EN OpenAlex) voor één subonderwerp mislukten definitief."""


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
# Kandidaten verzamelen uit arXiv EN OpenAlex
# ---------------------------------------------------------

def gather_candidates(queries: list[list[str]], category: str | None,
                      seen: dict[str, PaperCandidate] | None = None,
                      most_cited: bool = False) -> tuple[list[PaperCandidate], list[str]]:
    """Alle kandidaten voor een reeks zoekopdrachten, ontdubbeld op (genormaliseerde) titel. Staat
    eenzelfde paper zowel op arXiv als in OpenAlex, dan wordt de arXiv-versie gehouden (betrouwbare
    PDF) en krijgt die de publicatiegegevens van OpenAlex mee. Geeft (nieuwe kandidaten, fouten).
    most_cited: voor de EERSTE zoekopdracht ook de meest geciteerde OpenAlex-werken ophalen (27 okt 2026)."""
    seen = {} if seen is None else seen
    new, errors = [], []
    for i, terms in enumerate(queries):
        found: list[PaperCandidate] = []
        try:
            found += [candidate_from_arxiv(r) for r in search_with_fallback(terms, ARXIV_PER_QUERY, category)]
        except Exception as e:
            errors.append(f"arXiv {terms}: {e}")
        try:
            found += [candidate_from_openalex(w) for w in openalex.search_works(" ".join(terms), OPENALEX_PER_QUERY)]
            if most_cited and i == 0:
                found += [candidate_from_openalex(w) for w in openalex.search_most_cited(" ".join(terms), MOST_CITED_PER_SUBSECTION)]
        except Exception as e:
            errors.append(f"OpenAlex {terms}: {e}")
        for cand in found:
            key = openalex.normalize(cand.title)
            if not key or not cand.abstract or openalex.looks_like_non_paper(cand.title, cand.work_type):
                continue
            if key in seen:
                existing = seen[key]
                if existing.publication is None and cand.publication is not None:
                    existing.publication = cand.publication
                continue
            seen[key] = cand
            new.append(cand)
    return new, errors


# ---------------------------------------------------------
# Relevantiescore 1-5 (i.p.v. JA/NEE)
# ---------------------------------------------------------

RELEVANCE_PROMPT = """Je beoordeelt of een wetenschappelijk paper bruikbaar is als bron voor één
subsectie van een literatuurstudie. Je krijgt het hoofdonderwerp, het subonderwerp, en de titel +
abstract van het paper. Geef een score:
5 = behandelt precies dit subonderwerp binnen het hoofdonderwerp (zelfde taak/probleem EN relevante
    methode); sterke, directe bron.
4 = duidelijk relevant: zelfde taak of probleemsoort, levert bruikbaar bewijs voor dit subonderwerp.
3 = verwant maar zijdelings: ander toepassingsdomein (bv. medische beelden of hyperspectrale data
    terwijl het hoofdonderwerp algemene beeldclassificatie is), of raakt het subonderwerp maar
    terloops.
2 = zwak verband (deelt enkel een algemene term).
1 = niet relevant.
Wees streng: een paper uit een ander domein dat toevallig dezelfde techniek gebruikt, is hooguit 3,
tenzij het subonderwerp net over die techniek in het algemeen gaat.
TOEPASSINGSDOMEIN: noemt de titel of abstract een SPECIFIEK toepassingsdomein (medische beelden,
pneumonie/COVID, pathologie, emotieherkenning, landbouw, remote sensing, handschrift, ...) terwijl het
hoofdonderwerp algemeen is, dan is het hooguit 3 -- ook als de techniek precies past. Een 4 of 5 vraagt
een paper over het hoofdonderwerp in het algemeen (bv. op standaardbenchmarks zoals CIFAR/ImageNet).
Een paper over een ANDERE TAAK dan het hoofdonderwerp (bv. pose-estimatie, objectdetectie, segmentatie,
re-identificatie of generatieve beeldsynthese als doel, terwijl het hoofdonderwerp beeldclassificatie
is) is hooguit 2, ook als het subonderwerp er op het eerste gezicht bij past: de literatuurstudie gaat
over het hoofdonderwerp, niet over elk gebied dat de techniek gebruikt. Een algemeen methodepaper dat de
techniek zelf introduceert of systematisch evalueert (bv. op standaardbenchmarks) telt wel als relevant.
Antwoord UITSLUITEND met JSON: {"score": <1-5>, "reason": "<één zin>"}"""


def score_relevance(main_topic: str, subsection_title: str, cand: PaperCandidate) -> dict:
    abstract = cand.abstract[:3000] if cand.abstract else "(geen abstract beschikbaar; beoordeel op de titel)"
    user = (f"Hoofdonderwerp: {main_topic}\nSubonderwerp: {subsection_title}\n\n"
            f"Titel: {cand.title}\nAbstract: {abstract}")
    try:
        raw = _json_call(client_relevance, MODEL_RELEVANCE, RELEVANCE_PROMPT, user, base_tokens=150)
        score = int(raw.get("score"))
        return {"score": max(1, min(5, score)), "reason": str(raw.get("reason", ""))}
    except Exception as e:
        return {"score": 0, "reason": f"(beoordeling mislukt: {e})"}


# ---------------------------------------------------------
# Selectie: relevantie eerst, dan kwaliteitssignalen
# ---------------------------------------------------------

def _ensure_publication(cand: PaperCandidate):
    if cand.publication is None:
        cand.publication = check_publication_status(cand.title, authors=cand.authors, year=cand.year)


def _selection_key(item: tuple[PaperCandidate, dict]):
    cand, rel = item
    pub = cand.publication or {}
    # Bij gelijke relevantie gaat een geverifieerd standaardwerk voor (27 okt 2026).
    return (rel["score"], 1 if cand.seminal else 0, 1 if pub.get("is_likely_peer_reviewed") else 0,
            math.log1p(pub.get("cited_by_count") or 0), 1 if cand.pdf_url else 0, cand.year or 0)


def select_papers(scored: list[tuple[PaperCandidate, dict]], n: int) -> list[tuple[PaperCandidate, dict]]:
    eligible = [(c, r) for c, r in scored if r["score"] >= RELEVANCE_MIN]
    for cand, _ in eligible:
        _ensure_publication(cand)   # deterministisch (OpenAlex), geen LLM
    return sorted(eligible, key=_selection_key, reverse=True)[:n]


ALT_QUERIES_PROMPT = """De arXiv/OpenAlex-zoekopdrachten voor een subonderwerp van een literatuurstudie
leverden te weinig relevante papers op. Stel 3 NIEUWE zoekopdrachten voor, elk een lijst van 2-3 korte
vaktermen die samen met AND gecombineerd worden: gebruik ANDERE terminologie dan de mislukte
opdrachten (synoniemen, de gangbare namen van methodes of benchmarks binnen dit subonderwerp), en houd
ze breed genoeg om papers op te leveren.
Antwoord UITSLUITEND met JSON: {"search_queries": [["...", "..."], ...]}"""


def generate_alternative_queries(main_topic: str, subsection_title: str, used: list[list[str]]) -> list[list[str]]:
    from generate_outline import client as outline_client, MODEL as OUTLINE_MODEL
    try:
        raw = _json_call(outline_client, OUTLINE_MODEL, ALT_QUERIES_PROMPT,
                         f"Hoofdonderwerp: {main_topic}\nSubonderwerp: {subsection_title}\n"
                         f"Gebruikte zoekopdrachten: {json.dumps(used, ensure_ascii=False)}", base_tokens=400)
        return [[str(t) for t in q] for q in (raw.get("search_queries") or []) if isinstance(q, list) and q][:3]
    except Exception as e:
        print(f"  Alternatieve zoekopdrachten konden niet gegenereerd worden ({e}).")
        return []


# ---------------------------------------------------------
# Eén paper volledig verwerken, met hergebruik via de gedeelde cache
# ---------------------------------------------------------

def build_paper_result(cand: PaperCandidate, relevant: bool, relevance: dict | None = None,
                       full_text_extracted: bool = False, extraction: dict | None = None,
                       reliability: dict | None = None) -> dict:
    return {
        "title": cand.title,
        "paper_id": cand.paper_id,
        # Achterwaarts compatibel: oudere code en eerdere runs gebruiken "arxiv_id" als sleutel van
        # een paper. Voor papers die enkel via OpenAlex gevonden werden is dit de DOI-/OpenAlex-link.
        "arxiv_id": cand.paper_id,
        "source": cand.source,
        "categories": cand.categories,
        "published_year": cand.year,
        "authors": cand.authors,
        "abstract": cand.abstract,
        "relevant": relevant,
        "relevance": relevance,
        "seminal": cand.seminal,
        "work_type": cand.work_type,
        "full_text_extracted": full_text_extracted,
        "extraction": extraction,
        "reliability": reliability,
        "summary": render_extraction(extraction) if extraction else None,
        "hallucination_check": None,  # oud vrije-tekstformaat; vervangen door "reliability"
        "publication_check": cand.publication,
    }


def process_paper(cand: PaperCandidate, relevance: dict, cache: dict) -> dict:
    """
    Verwerkt één geselecteerd paper volledig (volledige tekst -> geverifieerde extractie met
    herstellus), of hergebruikt een eerder verwerkt resultaat uit de GEDEELDE cache als dit paper al
    in een vorig subonderwerp aan bod kwam. Dit voorkomt dubbele kosten en zorgt dat hetzelfde paper
    consistent behandeld wordt over subsecties heen.
    """
    if cand.paper_id in cache:
        print(f"  -> Al eerder verwerkt in een andere subsectie, hergebruik extractie: {cand.title}")
        result = dict(cache[cand.paper_id])
        result["relevant"], result["relevance"] = True, relevance
        return result

    print(f"  Verwerken ({relevance['score']}/5): {cand.title}")
    full_text = get_candidate_full_text(cand)
    source_text = full_text or f"[ENKEL DE ABSTRACT BESCHIKBAAR]\n{cand.abstract}"
    try:
        out = extract_with_verification(cand.title, source_text)
    except Exception as e:  # één paper mag de rest van de literatuurstudie niet laten falen
        print(f"    Extractie definitief mislukt ({e}); paper wordt niet gebruikt.")
        result = build_paper_result(cand, relevant=False, relevance=relevance)
        result["error"] = str(e)
        return result
    rel = out["reliability"]
    print(f"    -> {extraction_word_count(out['extraction'])} woorden, "
          f"{'betrouwbaar' if rel['reliable'] else 'NIET betrouwbaar'}"
          + (f" (na {rel['repair_rounds']} herstelronde(s))" if rel["repair_rounds"] else "")
          + (f", {len(rel['quotes_removed'])} citaat/citaten geschrapt" if rel["quotes_removed"] else ""))
    result = build_paper_result(cand, relevant=True, relevance=relevance, full_text_extracted=full_text is not None,
                                extraction=out["extraction"], reliability=rel)
    cache[cand.paper_id] = result
    return result


# ---------------------------------------------------------
# Eén subonderwerp doorlopen
# ---------------------------------------------------------

def run_subsection(subsection: dict, main_topic: str, cache: dict, papers_per_subsection: int = 5,
                   category: str | None = None, seminal: list[PaperCandidate] | None = None,
                   extract: bool = True) -> tuple[list[dict], dict]:
    """Zoeken -> scoren -> selecteren (-> extra zoekopdrachten als er te weinig zijn) -> verwerken.
    Geeft (resultaten, statistieken). Resultaten bevatten OOK de niet-geselecteerde kandidaten (met
    hun score en reden), zodat de selectie achteraf na te gaan is."""
    title = subsection["title"]
    queries = subsection.get("search_queries") or [subsection["search_terms"]]

    print("=" * 80)
    print(f"SUBONDERWERP {subsection['order']}: {title}")
    print(f"Zoekopdrachten: {queries}")

    # Eén subonderwerp waarvoor ALLE zoekopdrachten mislukken, mag de andere niet meesleuren: de
    # aanroeper (run_pipeline_for_outline) geeft pas op als ze ALLEMAAL mislukten.
    seen: dict = {}
    # Geverifieerde standaardwerken eerst (zie verify_seminal_works): ze krijgen dezelfde relevantiescore als
    # elke andere kandidaat, maar gaan bij gelijke score voor in de selectie.
    seminal_new = []
    for cand in seminal or []:
        key = openalex.normalize(cand.title)
        if key and key not in seen:
            seen[key] = cand
            seminal_new.append(cand)
    candidates, errors = gather_candidates(queries, category, seen, most_cited=True)
    candidates = seminal_new + candidates
    if not candidates and errors:
        print(f"Alle zoekopdrachten voor dit subonderwerp mislukten ({errors[0]}) -- verder zonder papers.")
        raise SubsectionSearchError("; ".join(errors))
    for err in errors:
        print(f"  (deels mislukt: {err})")

    scored = [(c, score_relevance(main_topic, title, c)) for c in candidates[:MAX_CANDIDATES_SCORED]]
    selected = select_papers(scored, papers_per_subsection)
    print(f"  {len(candidates)} kandidaten, {sum(r['score'] >= RELEVANCE_MIN for _, r in scored)} met score "
          f">= {RELEVANCE_MIN}, {len(selected)} geselecteerd")

    alt_queries = []
    if len(selected) < MIN_PAPERS_PER_SUBSECTION:
        alt_queries = generate_alternative_queries(main_topic, title, queries)
        print(f"  Te weinig relevante papers -- extra zoekopdrachten: {alt_queries}")
        extra, extra_errors = gather_candidates(alt_queries, category, seen)
        errors += extra_errors
        scored += [(c, score_relevance(main_topic, title, c)) for c in extra[:MAX_CANDIDATES_SCORED]]
        selected = select_papers(scored, papers_per_subsection)
        print(f"  Na extra zoekopdrachten: {len(selected)} geselecteerd")

    results = []
    selected_ids = {c.paper_id for c, _ in selected}
    for cand, rel in selected:
        # extract=False: enkel zoeken + scoren + selecteren (goedkope selectietest, zie preview_selection.py)
        results.append(process_paper(cand, rel, cache) if extract else build_paper_result(cand, True, rel))
    for cand, rel in scored:
        if cand.paper_id not in selected_ids:
            results.append(build_paper_result(cand, relevant=False, relevance=rel))

    usable = [r for r in results if r["relevant"] and (r.get("summary") or not extract)]
    stats = {
        "queries": queries, "alternative_queries": alt_queries, "search_errors": errors,
        "n_candidates": len(scored), "n_relevant": sum(r["score"] >= RELEVANCE_MIN for _, r in scored),
        "n_selected": len(usable), "dropped": not usable,
        "n_seminal_candidates": len(seminal_new),
        "seminal_selected": [r["title"] for r in usable if r.get("seminal")],
    }
    if not usable:
        print("  Geen enkel bruikbaar paper -- dit subonderwerp vervalt in het hoofdstuk.")
    return results, stats


# ---------------------------------------------------------
# Meetbare kwaliteit van de literatuurstap (voor de evaluatie)
# ---------------------------------------------------------

def compute_literature_metrics(papers: list[dict], subsection_stats: dict) -> dict:
    """Mechanische cijfers over de literatuurstap (geen LLM): zelfde soort procesmetrieken als het
    experimentdeel al had (zie evaluation/evaluate_pipeline_runs.py)."""
    n = len(papers)

    def pct(k):
        return round(100 * k / n, 1) if n else None

    rel = [p["reliability"] for p in papers]
    words = [extraction_word_count(p["extraction"]) for p in papers]
    return {
        "n_papers": n,
        "n_subsections": len(subsection_stats),
        "n_subsections_dropped": sum(s["dropped"] for s in subsection_stats.values()),
        "papers_per_subsection": {t: s["n_selected"] for t, s in subsection_stats.items()},
        "n_candidates_scored": sum(s["n_candidates"] for s in subsection_stats.values()),
        "pct_full_text": pct(sum(p["full_text_extracted"] for p in papers)),
        "pct_peer_reviewed": pct(sum(bool((p.get("publication_check") or {}).get("is_likely_peer_reviewed"))
                                     for p in papers)),
        "pct_initially_flagged": pct(sum((r["initial_issues"] or 0) > 0 for r in rel)),
        "n_repaired": sum((r["initial_issues"] or 0) > 0 and r["reliable"] for r in rel),
        "pct_unreliable": pct(sum(not r["reliable"] for r in rel)),
        "extraction_words_mean": round(sum(words) / n) if n else None,
        "extraction_words_min": min(words) if words else None,
        "quotes_kept": sum(len(p["extraction"]["quotes"]) for p in papers),
        "quotes_removed": sum(len(r["quotes_removed"]) for r in rel),
        "key_numbers_kept": sum(len(p["extraction"]["key_numbers"]) for p in papers),
        "key_numbers_removed": sum(len(r["numbers_removed"]) for r in rel),
    }


# ---------------------------------------------------------
# Volledige outline doorlopen + overkoepelende paper-index bijhouden
# ---------------------------------------------------------

def seminal_metrics(seminal_log: list[dict], processed) -> dict:
    """Hoeveel voorgestelde standaardwerken echt bestaan (verzonnen titels = een meetbare foutbron van het
    taalmodel) en hoeveel er in de literatuurstudie belandden."""
    return {
        "seminal_proposed": len(seminal_log),
        "seminal_verified": sum(e["status"] == "verified" for e in seminal_log),
        "seminal_not_found": sum(e["status"] == "not_found" for e in seminal_log),
        "seminal_metadata_mismatch": sum(e["status"] == "metadata_mismatch" for e in seminal_log),
        "seminal_in_review": sum(1 for p in processed if p.get("seminal") and p.get("extraction")),
    }


def save_paper_index(main_topic: str, paper_subsections: dict, folder: str,
                     failed_searches: dict | None = None, subsection_stats: dict | None = None,
                     metrics: dict | None = None) -> str:
    os.makedirs(folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{folder}/paper_index_{timestamp}.json"

    index = {
        "main_topic": main_topic,
        "generated_at": timestamp,
        "papers": paper_subsections,
        # Subonderwerpen waarvoor alle zoekopdrachten mislukten (geen papers wegens een fout, niet
        # omdat er geen literatuur bestaat) -- belangrijk voor de evaluatie.
        "failed_searches": failed_searches or {},
        "subsections": subsection_stats or {},
        "metrics": metrics or {},
    }

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(index, f, indent=2, ensure_ascii=False)

    print(f"\nOverkoepelende paper-index opgeslagen in: {filename}")
    return filename


def run_pipeline_for_outline(outline: dict, max_results: int = 5,
                              category: str | None = None,
                              base_output_folder: str = "data/papers") -> str:
    """max_results = aantal papers dat per subonderwerp geselecteerd wordt (uit een veel bredere
    kandidatenpool, zie run_subsection())."""
    main_topic = outline["main_topic"]
    safe_main_topic = main_topic.replace(" ", "_").replace("/", "_")
    output_folder = os.path.join(base_output_folder, safe_main_topic)

    cache: dict = {}               # paper_id -> volledig resultaat, gedeeld over ALLE subonderwerpen
    paper_subsections: dict = {}   # paper_id -> {"title": ..., "used_in": [subsectie-titels]}
    failed_searches: dict = {}     # subsectie-titel -> foutmelding (alle bronnen onbereikbaar)
    subsection_stats: dict = {}

    subsections = sorted(outline["subsections"], key=lambda s: s["order"])
    seminal_by_order, seminal_log = verify_seminal_works(outline)

    for subsection in subsections:
        try:
            sub_results, stats = run_subsection(subsection, main_topic, cache,
                                                papers_per_subsection=max_results, category=category,
                                                seminal=seminal_by_order.get(subsection["order"]))
        except SubsectionSearchError as e:
            failed_searches[subsection["title"]] = str(e)
            sub_results = []
            stats = {"queries": subsection.get("search_queries"), "alternative_queries": [],
                     "search_errors": [str(e)], "n_candidates": 0, "n_relevant": 0, "n_selected": 0,
                     "dropped": True}
        subsection_stats[subsection["title"]] = stats

        for r in sub_results:
            if not r["relevant"]:
                continue
            entry = paper_subsections.setdefault(
                r["paper_id"], {"title": r["title"], "used_in": []}
            )
            entry["used_in"].append(subsection["title"])

        # Ook bij een mislukte zoekopdracht een (leeg) bestand wegschrijven: generate_chapter.py
        # verwacht er één per subonderwerp (en slaat een subonderwerp zonder papers over).
        save_results(subsection["title"], sub_results, folder=output_folder)

    if failed_searches and len(failed_searches) == len(subsections):
        raise RuntimeError(
            f"Zoeken mislukte voor ALLE {len(subsections)} subonderwerpen "
            f"(eerste fout: {next(iter(failed_searches.values()))})."
        )
    if failed_searches:
        print(f"\nWAARSCHUWING: zoeken mislukte voor {len(failed_searches)}/"
              f"{len(subsections)} subonderwerp(en): {', '.join(failed_searches)}")

    metrics = compute_literature_metrics(list(c for c in cache.values() if c.get("extraction")), subsection_stats)
    metrics.update(seminal_metrics(seminal_log, cache.values()))
    print(f"\nLiteratuurstap: {metrics['n_papers']} papers, {metrics['n_subsections_dropped']} subonderwerp(en) "
          f"vervallen, {metrics['pct_peer_reviewed']}% peer reviewed, {metrics['pct_unreliable']}% niet "
          f"betrouwbaar, gemiddeld {metrics['extraction_words_mean']} woorden per extractie.")
    metrics["seminal_works"] = seminal_log
    return save_paper_index(main_topic, paper_subsections, folder=output_folder,
                            failed_searches=failed_searches, subsection_stats=subsection_stats, metrics=metrics)


# ---------------------------------------------------------
# Alles samen
# ---------------------------------------------------------

if __name__ == "__main__":
    outline_file = find_latest_outline()
    print(f"Outline inladen uit: {outline_file}")

    outline = load_outline(outline_file)
    print(f"Hoofdonderwerp: {outline['main_topic']}")
    print(f"{len(outline['subsections'])} subonderwerpen gevonden.\n")

    run_pipeline_for_outline(outline, max_results=5, category=None)
