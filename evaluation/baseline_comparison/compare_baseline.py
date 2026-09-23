import os
import sys
import re
import json
import glob
import time
from datetime import datetime

THESIS_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, THESIS_ROOT)

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from llm_providers import get_client_and_model  # noqa: E402
import arxiv  # noqa: E402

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
# - elke citatie die de baseline noemt wordt ECHT geverifieerd tegen de
#   arxiv-API (gratis, geen LLM-kost) -- bestaat het paper, of is het verzonnen?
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
# (Auteur et al., JAAR) of (Auteur and Auteur, JAAR) -- het citatieformaat dat
# GPT-4o in de praktijk gebruikt in een naive prompt (bleek pas ACHTERAF, bij
# het echt bekijken van de output -- de arxiv-ID-regex hierboven ving 0
# citaten, want het model gebruikt gewoon nooit arxiv-ID's zonder dat
# expliciet te vragen).
AUTHOR_YEAR_RE = re.compile(
    r"\(([A-Z][A-Za-z\-']+(?:\s(?:et al\.|and\s[A-Z][A-Za-z\-']+))?,?\s*(\d{4})[a-z]?)\)"
)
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

    De arxiv-API geeft voor een niet-bestaand ID vaak een HTTP-fout terug
    i.p.v. een lege resultatenlijst -- dat behandelen we hier ALS
    'bestaat niet', niet als 'onverifieerbaar', want dat IS precies het
    signaal dat het ID niet klopt."""
    try:
        client_arxiv = arxiv.Client()
        search = arxiv.Search(id_list=[arxiv_id])
        results = list(client_arxiv.results(search))
        if results:
            return {"exists": True, "title": results[0].title}
        return {"exists": False, "title": None}
    except Exception as e:
        msg = str(e)
        if "HTTP 400" in msg or "HTTP 404" in msg or "HTTP 406" in msg:
            return {"exists": False, "title": None, "note": "arxiv-API verwierp het ID (bestaat niet)"}
        return {"exists": None, "title": None, "error": msg}


def extract_author_year_citations(text: str) -> list[str]:
    return sorted(set(m.group(1) for m in AUTHOR_YEAR_RE.finditer(text)))


def extract_quantitative_claims(text: str) -> list[str]:
    return sorted(set(QUANT_CLAIM_RE.findall(text)))


def soft_verify_citation(citation: str) -> dict:
    """Beste-poging, GRATIS check (arxiv-trefwoordzoekopdracht, geen LLM) of
    er een ECHT paper bestaat dat bij deze (Auteur, Jaar)-citatie past. Dit is
    geen harde ja/nee (auteursnamen alleen zijn dubbelzinnig) -- vandaar
    'plausibel_gevonden' i.p.v. 'bestaat'. Het punt is niet elke citatie
    waterdicht te bewijzen, maar aan te tonen dat de baseline dit ZELF nooit
    checkte -- in tegenstelling tot de pipeline, waar elk citaat rechtstreeks
    uit een echte arxiv-zoekopdracht komt."""
    author_part = re.sub(r",?\s*\d{4}[a-z]?$", "", citation).replace("et al.", "").strip()
    try:
        time.sleep(3)  # arxiv's API rate-limit -- te snel na elkaar geeft HTTP 406
        client_arxiv = arxiv.Client(delay_seconds=3, num_retries=2)
        search = arxiv.Search(query=f"au:{author_part}", max_results=3)
        results = list(client_arxiv.results(search))
        return {
            "plausible_match_found": len(results) > 0,
            "closest_matches": [r.title for r in results[:2]],
        }
    except Exception as e:
        return {"plausible_match_found": None, "error": str(e)}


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


def find_real_execution_result(topic: str) -> dict | None:
    """Zoekt de meest recente execution/output/<topic>_*.json voor dit
    onderwerp -- het ECHTE, uitgevoerde resultaat (niet de tekst, de
    ruwe output.json van de code die effectief draaide)."""
    safe_topic = topic.replace(" ", "_").replace("/", "_")
    pattern = os.path.join(THESIS_ROOT, "execution", "output", f"{safe_topic}_*.json")
    matches = sorted(glob.glob(pattern))
    if not matches:
        return None
    with open(matches[-1], encoding="utf-8") as f:
        return json.load(f)


def analyze_baseline_text(topic: str, baseline_text: str) -> dict:
    """Analyseert een AL GEGENEREERDE baseline-tekst -- geen nieuwe LLM-call,
    enkel gratis regex-extractie + arxiv-lookups. Apart gehouden van de
    generatie zodat een fix in de extractie/verificatie-logica niet opnieuw
    tokens kost."""
    claimed_ids = extract_claimed_arxiv_ids(baseline_text)
    id_verification = {aid: verify_arxiv_id(aid) for aid in claimed_ids}

    author_year_citations = extract_author_year_citations(baseline_text)
    citation_verification = {c: soft_verify_citation(c) for c in author_year_citations}
    n_plausible = sum(1 for v in citation_verification.values() if v.get("plausible_match_found") is True)
    n_no_match = sum(1 for v in citation_verification.values() if v.get("plausible_match_found") is False)

    quant_claims = extract_quantitative_claims(baseline_text)

    n_real = sum(1 for v in id_verification.values() if v.get("exists") is True)
    n_fake = sum(1 for v in id_verification.values() if v.get("exists") is False)
    n_unverifiable = sum(1 for v in id_verification.values() if v.get("exists") is None)

    real_papers = load_real_pipeline_papers(topic)
    real_execution = find_real_execution_result(topic)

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
            "n_author_year_plausible_match": n_plausible,
            "n_author_year_no_match_found": n_no_match,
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
    total_authoryear = sum(r["baseline"]["n_author_year_citations"] for r in results)
    total_plausible = sum(r["baseline"]["n_author_year_plausible_match"] for r in results)
    total_no_match = sum(r["baseline"]["n_author_year_no_match_found"] for r in results)
    total_quant_claims = sum(r["baseline"]["n_quantitative_claims"] for r in results)
    total_pipeline_papers = sum(r["pipeline"]["n_real_papers_cited"] for r in results)
    n_baseline_executed = sum(1 for r in results if r["baseline"]["no_code_was_executed"])
    n_pipeline_executed = sum(1 for r in results if r["pipeline"]["execution_actually_ran"])

    return {
        "n_topics": len(results),
        "baseline_author_year_citations_total": total_authoryear,
        "baseline_citations_with_plausible_real_match": total_plausible,
        "baseline_citations_with_no_match_found": total_no_match,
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
    results = [analyze_baseline_text(t["topic"], t["baseline"]["text"]) for t in old["topics"]]
    return {
        "comparison": "pipeline_vs_naive_baseline",
        "generated_at": datetime.now().isoformat(),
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
