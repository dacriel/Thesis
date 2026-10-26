import os
import sys
import json
import requests
from datetime import datetime
from dotenv import load_dotenv
import arxiv
import fitz  # PyMuPDF
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from llm_providers import get_client_and_model  # noqa: E402

# Windows-console-encoding (cp1252) kan crashen op bepaalde Unicode-tekens in
# AI-gegenereerde tekst (bv. accenten buiten West-Europese talen) — dit voorkomt
# dat een print() de hele pipeline halverwege laat crashen.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

load_dotenv()

# Zie llm_providers.py: 3 aparte stages hier, elk met een eigen gewichtsklasse
# -- is_relevant() is een goedkope JA/NEE-classificatie (licht), extract_deep_
# summary()/summarize_paper() doen de eigenlijke extractie (middelmatig),
# check_hallucination() is een aparte, gefocuste controlestap (middelmatig).
client_relevance, MODEL_RELEVANCE = get_client_and_model("literature_relevance_check")
client, MODEL = get_client_and_model("literature_extraction")
client_hallucination, MODEL_HALLUCINATION = get_client_and_model("literature_hallucination_check")


# ---------------------------------------------------------
# STAP 1: Retrieval — betere arXiv-query met AND-combinatie
# ---------------------------------------------------------

def build_and_query(terms: list[str], field: str = "all") -> str:
    quoted_terms = [f'{field}:"{term}"' for term in terms]
    return " AND ".join(quoted_terms)


# ---------------------------------------------------------
# Beleefd omgaan met de arXiv-API (26 okt 2026). Vanaf 23 sep 2026 faalde de
# literatuurstudie in ELKE run met "HTTP 406" (4 van de 5 laatste volledige runs,
# telkens al bij het eerste subonderwerp). Oorzaak: arXiv blokkeert tijdelijk een
# IP dat te snel na elkaar vraagt (eerst HTTP 429, daarna een tijd HTTP 406) --
# zichtbaar in compare_baseline van 23 sep, vol 429's. Deze code maakte dat
# makkelijk: per zoekopdracht een NIEUWE arxiv.Client() (dus de ingebouwde 3s
# wachttijd gold nooit tussen opdrachten), de client zelf probeerde 3x opnieuw
# met slechts 3s ertussen, en call_with_retry() deed dat nog eens 3x na 5/10s:
# tot 12 verzoeken in ~30s, precies wat een blokkade uitlokt. Bovendien vroeg
# elke opdracht 100 resultaten (page_size-standaard) terwijl er 4 nodig zijn.
# Nu: één gedeelde client (de 3s-regel van de arXiv-gebruiksvoorwaarden geldt
# over ALLE zoekopdrachten heen), kleine pagina's, en bij rate limiting/
# serverfouten een LANGE oplopende wachttijd i.p.v. snel opnieuw proberen.
# ---------------------------------------------------------

_ARXIV_CLIENT = arxiv.Client(page_size=10, delay_seconds=3.0, num_retries=0)
ARXIV_RETRY_STATUSES = {406, 429, 500, 502, 503, 504}
ARXIV_BACKOFF_SECONDS = (30, 60, 120, 240)  # samen ~7,5 min voor we het opgeven


def search_arxiv(terms: list[str], max_results=5, category: str | None = None):
    query = build_and_query(terms, field="all")
    if category:
        query = f"({query}) AND cat:{category}"

    search = arxiv.Search(
        query=query,
        max_results=max_results,
        sort_by=arxiv.SortCriterion.Relevance
    )
    return arxiv_results(search)


def arxiv_results(search: arxiv.Search) -> list:
    """Voert een arxiv.Search uit via de gedeelde, beleefde client (zie hierboven). Ook bruikbaar
    buiten de pipeline (bv. evaluation/baseline_comparison), zodat ALLE arXiv-verkeer van dit
    project dezelfde 3s-regel en dezelfde lange backoff volgt."""
    for attempt in range(len(ARXIV_BACKOFF_SECONDS) + 1):
        try:
            return list(_ARXIV_CLIENT.results(search))
        except (arxiv.HTTPError, arxiv.UnexpectedEmptyPageError, requests.exceptions.ConnectionError) as e:
            retryable = not isinstance(e, arxiv.HTTPError) or e.status in ARXIV_RETRY_STATUSES
            if not retryable or attempt == len(ARXIV_BACKOFF_SECONDS):
                raise
            wait = ARXIV_BACKOFF_SECONDS[attempt]
            print(f"  arXiv weigert/faalt ({e}); waarschijnlijk rate limiting -- wacht {wait}s "
                  f"(poging {attempt + 1}/{len(ARXIV_BACKOFF_SECONDS) + 1})...")
            time.sleep(wait)


# ---------------------------------------------------------
# NIEUW: PDF downloaden en tekst extraheren
# ---------------------------------------------------------

def download_pdf(pdf_url: str, save_path: str) -> str:
    response = requests.get(pdf_url, timeout=30)
    response.raise_for_status()
    with open(save_path, "wb") as f:
        f.write(response.content)
    return save_path


def extract_text_from_pdf(pdf_path: str, max_chars: int = 60000) -> str:
    """
    Haalt platte tekst uit een PDF. max_chars beperkt de lengte om te vermijden
    dat een extreem lang paper je context window/kosten laat ontploffen.
    """
    doc = fitz.open(pdf_path)
    full_text = ""
    for page in doc:
        full_text += page.get_text()
    doc.close()

    if len(full_text) > max_chars:
        full_text = full_text[:max_chars] + "\n\n[TEKST INGEKORT WEGENS LENGTE]"

    return full_text


_last_pdf_request = 0.0
PDF_DELAY_SECONDS = 3.0  # zelfde beleefdheidsregel als voor de API (zie search_arxiv)


def get_full_text(paper, folder: str = "data/pdfs", max_retries: int = 2, timeout: int = 60) -> str | None:
    global _last_pdf_request
    os.makedirs(folder, exist_ok=True)
    safe_id = paper.entry_id.split("/")[-1]
    pdf_path = f"{folder}/{safe_id}.pdf"

    for attempt in range(max_retries + 1):
        try:
            time.sleep(max(0.0, PDF_DELAY_SECONDS - (time.time() - _last_pdf_request)))
            _last_pdf_request = time.time()
            response = requests.get(paper.pdf_url, timeout=timeout)
            response.raise_for_status()
            with open(pdf_path, "wb") as f:
                f.write(response.content)
            return extract_text_from_pdf(pdf_path)
        except Exception as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"Poging {attempt + 1} mislukt ({e}), probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                print(f"Kon volledige tekst niet ophalen voor {paper.title} na {max_retries + 1} pogingen: {e}")
                return None


# ---------------------------------------------------------
# STAP 2a: Relevantiecheck (blijft op abstract, want dat is
# snel en goedkoop genoeg om vroeg te filteren)
# ---------------------------------------------------------

def is_relevant(topic: str, title: str, abstract: str) -> bool:
    prompt = f"""Onderwerp van het onderzoek: {topic}

Paper titel: {title}
Paper abstract: {abstract}

Is dit paper inhoudelijk relevant voor het onderzoeksonderwerp? Antwoord met exact
één woord: JA of NEE."""

    response = client_relevance.chat.completions.create(
        model=MODEL_RELEVANCE,
        max_tokens=5,
        messages=[{"role": "user", "content": prompt}]
    )
    answer = response.choices[0].message.content.strip().upper()
    return answer.startswith("JA")


# ---------------------------------------------------------
# STAP 2b: Samenvatten — nu op basis van VOLLEDIGE TEKST
# ---------------------------------------------------------

DEEP_EXTRACTION_SYSTEM_PROMPT = """Je bent een academische onderzoeksassistent die een
grondige, gestructureerde extractie maakt van een wetenschappelijk paper, bedoeld als
bouwsteen voor een latere literatuurstudie.

Je krijgt de titel en de volledige tekst (of een groot deel ervan) van een paper. Extraheer
de volgende onderdelen, zo gedetailleerd mogelijk (elk deel mag ongeveer 10 zinnen lang zijn, indien je hier zoveel over kan vertellen):

1. ONDERZOEKSVRAAG/PROBLEEMSTELLING: wat is het specifieke probleem of de vraag die dit
   paper aanpakt? Waarom is dit relevant/nodig (de motivatie)?

2. METHODOLOGIE: hoe pakken de auteurs dit aan? Wees concreet — welke aanpak, welk soort
   model/systeem/experiment, welke data of setup gebruiken ze? Niet enkel "ze gebruiken
   machine learning" maar wat voor soort, met welke configuratie indien vermeld.

3. BELANGRIJKSTE RESULTATEN: wat zijn de concrete bevindingen? Vermeld exacte cijfers,
   percentages, of scores waar die in de tekst staan. Wees specifiek in plaats van vaag
   ("verbetert de score" i.p.v. "verbetert de score met 12%, van 0.71 naar 0.83").

4. BEPERKINGEN: welke beperkingen, zwaktes, of open vragen vermelden de auteurs zelf
   (vaak in een 'Limitations' of 'Discussion'-sectie)? Als dit niet expliciet vermeld
   wordt, schrijf dan "Niet expliciet vermeld door de auteurs" — verzin niets.

5. RELEVANTE CITATEN: geef 1-3 korte, letterlijke citaten (max 25 woorden elk) uit de
   tekst die een kernpunt goed illustreren en mogelijk bruikbaar zijn in een latere tekst.
   Vermeld ze exact zoals ze in de brontekst staan, tussen aanhalingstekens.

BELANGRIJKE REGELS:
- Gebruik UITSLUITEND informatie die letterlijk in de gegeven tekst staat.
- Verzin GEEN cijfers, resultaten, methodes of claims die niet expliciet vermeld worden.
- Als iets niet in de tekst staat, schrijf dan expliciet "Niet vermeld in de tekst" in
  plaats van te gokken of iets in te vullen.
- Als de tekst is ingekort ('[TEKST INGEKORT WEGENS LENGTE]'), baseer je extractie enkel
  op het deel dat je wel gekregen hebt.

Antwoord in dit exacte formaat:

ONDERZOEKSVRAAG: <tekst>

METHODOLOGIE: <tekst>

RESULTATEN: <tekst>

BEPERKINGEN: <tekst>

CITATEN:
- "<citaat 1>"
- "<citaat 2>"
- ...
"""

SYSTEM_PROMPT = """Je bent een academische onderzoeksassistent. Je krijgt de titel en de
volledige tekst (of een groot deel ervan) van een wetenschappelijk paper. Je taak:

1. Vat het paper samen in 4-6 zinnen, in het Engels, in je eigen woorden. Behandel kort:
   het probleem/de motivatie, de gebruikte methode/aanpak, en de belangrijkste resultaten.
2. Lijst de belangrijkste bevindingen/bijdragen op als bullet points (max 6).

BELANGRIJKE REGELS:
- Gebruik UITSLUITEND informatie die letterlijk in de gegeven tekst staat.
- Verzin GEEN cijfers, resultaten, methodes of claims die niet expliciet vermeld worden.
- Als iets niet in de tekst staat (bv. exacte scores, dataset-namen), laat het dan gewoon
  weg in plaats van te gokken.
- Als de tekst is ingekort ('[TEKST INGEKORT WEGENS LENGTE]'), baseer je samenvatting
  enkel op het deel dat je wel gekregen hebt en vermeld dit niet als een probleem, focus
  gewoon op wat beschikbaar is.
- Antwoord in dit exacte formaat:

SAMENVATTING: <4-6 zinnen>
KERNBEVINDINGEN:
- <bevinding 1>
- <bevinding 2>
- ...
"""

# Beide functies hieronder kregen een retry-lus toegevoegd (22 sep 2026) --
# voorheen deden ze maar 1 kale API-aanroep zonder validatie, wat prima was
# toen dit altijd GPT-4o was (dat vrijwel nooit iets leegs/afgekapts teruggeeft).
# Sinds "literature_extraction" ook op Kimi K2.6 kan staan (een REASONING-model
# dat onzichtbare 'reasoning_tokens' uit hetzelfde max_tokens-budget verbruikt
# vóór het zichtbare antwoord) bleek dat EMPIRISCH niet meer veilig: dezelfde
# prompt/model/max_tokens gaf de ene keer een volledig, goed antwoord, de
# andere keer een LEEG antwoord (het hele budget ging op aan reasoning) — én,
# subtieler, soms een NIET-leeg maar AFGEKAPT antwoord (bv. slechts de eerste
# sectiekop) omdat de reasoning bijna, maar niet helemaal, het volledige
# budget opsoupeerde. Een kale "is de tekst niet leeg?"-check mist dat tweede
# geval. Daarom hier expliciet op finish_reason == "length" controleren (de
# officiële indicator dat de aanroep afgekapt werd door het tokenbudget), NIET
# enkel op een lege string — en het budget elke poging verhogen.

def summarize_paper(title: str, full_text: str, max_retries: int = 2) -> str:
    if not full_text:
        return "Geen volledige tekst beschikbaar voor dit paper."

    user_prompt = f"Titel: {title}\n\nVolledige tekst:\n{full_text}"

    for attempt in range(max_retries + 1):
        response = client.chat.completions.create(
            model=MODEL,
            max_tokens=1800 + attempt * 1800,  # oploop bij afkapping (zie toelichting hierboven)
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt}
            ]
        )
        text = response.choices[0].message.content
        truncated = response.choices[0].finish_reason == "length"
        if text and not truncated:
            return text
        print(f"    summarize_paper(): {'afgekapt' if truncated else 'leeg'} antwoord "
              f"(poging {attempt + 1}/{max_retries + 1}), probeer opnieuw met groter budget...")
    return "Kon geen samenvatting genereren (model bleef leeg/afgekapt antwoorden na meerdere pogingen)."

def extract_deep_summary(title: str, full_text: str, max_retries: int = 2) -> str:
    if not full_text:
        return "Geen volledige tekst beschikbaar voor dit paper."

    user_prompt = f"Titel: {title}\n\nVolledige tekst:\n{full_text}"

    for attempt in range(max_retries + 1):
        response = client.chat.completions.create(
            model=MODEL,
            max_tokens=2800 + attempt * 2200,  # oploop bij afkapping (zie toelichting hierboven)
            messages=[
                {"role": "system", "content": DEEP_EXTRACTION_SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt}
            ]
        )
        text = response.choices[0].message.content
        truncated = response.choices[0].finish_reason == "length"
        if text and not truncated:
            return text
        print(f"    extract_deep_summary(): {'afgekapt' if truncated else 'leeg'} antwoord "
              f"(poging {attempt + 1}/{max_retries + 1}), probeer opnieuw met groter budget...")
    return "Kon geen extractie genereren (model bleef leeg/afgekapt antwoorden na meerdere pogingen)."

# ---------------------------------------------------------
# STAP 4: Hallucinatiecheck — nu tegen de volledige tekst
# ---------------------------------------------------------

def check_hallucination(source_text: str, extraction: str) -> str:
    prompt = f"""Hier is de (volledige of ingekorte) brontekst van een paper en een
gestructureerde extractie die daarvan gemaakt werd.

BRONTEKST:
{source_text}

EXTRACTIE:
{extraction}

Controleer grondig op TWEE zaken:

1. INHOUDELIJKE CLAIMS: bevat de extractie (onderzoeksvraag, methodologie, resultaten,
   beperkingen) enige claim, cijfer, of bewering die niet letterlijk of duidelijk
   afgeleid kan worden uit de brontekst? Let ook op subtiele betekenisverschuivingen
   (bv. een eigenschap die aan het verkeerde onderdeel wordt toegeschreven, of een
   voorzichtige claim die te stellig wordt weergegeven).

2. CITATEN: controleer elk citaat onder "CITATEN" afzonderlijk. Komt het EXACT
   (woord voor woord) voor in de brontekst? Een citaat dat licht herschreven,
   ingekort zonder '...', of parafraseerd is telt als een probleem, ook al is de
   strekking correct.

Antwoord in dit exacte formaat:

INHOUDELIJK OORDEEL: <GEEN PROBLEMEN of PROBLEMEN GEVONDEN>
INHOUDELIJKE DETAILS: <leg uit welke claim problematisch is, of 'n.v.t.'>

CITATEN OORDEEL: <ALLE CITATEN CORRECT of PROBLEMEN GEVONDEN>
CITATEN DETAILS: <geef aan welk citaat niet exact overeenkomt en waarom, of 'n.v.t.'>"""

    response = client_hallucination.chat.completions.create(
        model=MODEL_HALLUCINATION,
        max_tokens=400,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content


# ---------------------------------------------------------
# Opslaan van resultaten
# ---------------------------------------------------------

def save_results(topic: str, results: list[dict], folder: str = "data/papers"):
    os.makedirs(folder, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = topic.replace(" ", "_").replace("/", "_")
    filename = f"{folder}/{safe_topic}_{timestamp}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"\nResultaten opgeslagen in: {filename}")
    return filename


# ---------------------------------------------------------
# Alles samen: retrieval -> relevantie -> full text -> samenvatting -> check
# ---------------------------------------------------------

if __name__ == "__main__":
    topic = "large language models for scientific research"

    papers = search_arxiv(
        terms=["large language model", "scientific research"],
        max_results=5,
        category="cs.CL"
    )

    if not papers:
        print("Geen papers gevonden. Probeer je query of category aan te passen.")

    all_results = []

    for paper in papers:
        print("=" * 80)
        print("Titel:", paper.title)
        print("Categorieën:", paper.categories)

        relevant = is_relevant(topic, paper.title, paper.summary)
        print("Relevant volgens model:", "JA" if relevant else "NEE")

        result = {
            "title": paper.title,
            "arxiv_id": paper.entry_id,
            "categories": paper.categories,
            "published_year": paper.published.year,
            "authors": [a.name for a in paper.authors],
            "abstract": paper.summary,
            "relevant": relevant,
            "full_text_extracted": False,
            "summary": None,
            "hallucination_check": None,
        }

        if not relevant:
            print("(Overgeslagen wegens niet-relevant)")
            all_results.append(result)
            continue

        print("\nVolledige tekst ophalen...")
        full_text = get_full_text(paper)

        if full_text is None:
            print("Val terug op samenvatting op basis van abstract...")
            summary = extract_deep_summary(paper.title, paper.abstract if hasattr(paper, "abstract") else paper.summary)
            check = check_hallucination(paper.summary, summary)
        else:
            result["full_text_extracted"] = True
            print("\n=== SAMENVATTING VAN HET MODEL (op basis van volledige tekst) ===")
            summary = extract_deep_summary(paper.title, full_text)
            print(summary)

            print("\n=== HALLUCINATIE-CHECK ===")
            check = check_hallucination(full_text, summary)
            print(check)

        result["summary"] = summary
        result["hallucination_check"] = check
        all_results.append(result)

    save_results(topic, all_results)