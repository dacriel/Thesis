import os
import re
import sys
import json
import requests
import unicodedata
from dataclasses import dataclass, field
from datetime import datetime
from dotenv import load_dotenv
import arxiv
import fitz  # PyMuPDF
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from llm_providers import get_client_and_model  # noqa: E402
import paths  # noqa: E402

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


def get_full_text(paper, folder: str = paths.PDFS, max_retries: int = 2, timeout: int = 60) -> str | None:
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


# =====================================================================
# VERSIE 2 VAN DE LITERATUURSTAP (26 okt 2026)
# =====================================================================
# De eerste volledige run op de nieuwe pc toonde vier zwaktes: dunne extracties (223-321 woorden
# per paper, terwijl de prompt ~10 zinnen per onderdeel vraagt), weinig papers (4 per subonderwerp,
# 9 in totaal, één subonderwerp met 0), een mild relevantie-oordeel (JA/NEE), en een hallucinatie-
# check die problemen enkel SIGNALEERDE (3/9 papers met inhoudelijke problemen, 7/9 met niet-
# letterlijke citaten) -- waarna een deelhypothese toch op zo'n gemarkeerd preprint gebouwd werd.
# Daarom hieronder, met hetzelfde principe als het experimentdeel (aparte checks, deterministisch
# waar het kan, een lus met feedback):
#   - een GESTRUCTUREERDE extractie (JSON-velden + een lijst kerncijfers), met een
#     volledigheidscheck per veld;
#   - citaten en kerncijfers DETERMINISTISCH tegen de brontekst gecontroleerd (geen LLM);
#   - een gestructureerde hallucinatiecheck + HERSTELLUS (max. 2 rondes) i.p.v. enkel een
#     waarschuwing; blijft er een probleem, dan is het paper "niet betrouwbaar";
#   - kandidaten uit arXiv EN OpenAlex, met een relevantiescore 1-5 (zie run_chapter_pipeline.py).
# De oude functies hierboven (extract_deep_summary, check_hallucination, is_relevant) blijven
# bestaan voor de modelvergelijking (evaluation/model_comparison/compare_models.py).

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import openalex  # noqa: E402

MIN_FIELD_WORDS = 40          # een tekstveld korter dan dit wordt apart opnieuw gevraagd
MAX_REPAIR_ROUNDS = 2
NOT_MENTIONED = "Not mentioned in the text"
TEXT_FIELDS = ["research_question", "methodology", "experimental_setup", "results", "limitations"]


@dataclass
class PaperCandidate:
    """Eén kandidaat-paper, ongeacht de bron (arXiv of OpenAlex)."""
    paper_id: str                    # canonieke link: arXiv-abs-URL, anders DOI- of OpenAlex-URL
    title: str
    authors: list[str]
    year: int | None
    abstract: str
    pdf_url: str | None
    source: str                      # "arxiv" of "openalex"
    arxiv_id: str | None = None      # kort arXiv-ID (bv. "1706.03762"), indien op arXiv
    categories: list[str] = field(default_factory=list)
    publication: dict | None = None  # publicatiestatus + citaties (check_publication_status-formaat)
    work_type: str | None = None     # OpenAlex-type (article, preprint, dataset, ...), indien bekend
    seminal: bool = False            # voorgesteld als standaardwerk EN geverifieerd in OpenAlex (27 okt 2026)


def candidate_from_arxiv(result) -> PaperCandidate:
    short_id = re.sub(r"v\d+$", "", result.get_short_id())
    return PaperCandidate(
        paper_id=f"https://arxiv.org/abs/{short_id}", title=result.title,
        authors=[a.name for a in result.authors], year=result.published.year, abstract=result.summary,
        pdf_url=result.pdf_url, source="arxiv", arxiv_id=short_id, categories=list(result.categories),
    )


def candidate_from_openalex(work: dict) -> PaperCandidate:
    from check_publication_status import publication_info_from_work
    arxiv_id = openalex.work_arxiv_id(work)
    paper_id = f"https://arxiv.org/abs/{arxiv_id}" if arxiv_id else (work.get("doi") or work.get("id"))
    return PaperCandidate(
        paper_id=paper_id, title=openalex.work_title(work), authors=openalex.work_authors(work),
        year=work.get("publication_year"), abstract=openalex.work_abstract(work),
        pdf_url=openalex.work_pdf_url(work), source="openalex", arxiv_id=arxiv_id,
        publication=publication_info_from_work(work), work_type=work.get("type"),
    )


def get_candidate_full_text(cand: PaperCandidate, folder: str = paths.PDFS, max_retries: int = 2) -> str | None:
    """Volledige tekst van een kandidaat (PDF via PyMuPDF), of None. Niet-arXiv-links leveren soms een
    HTML-pagina i.p.v. een PDF (uitgeverspagina, paywall): die worden herkend en niet als tekst gebruikt."""
    global _last_pdf_request
    if not cand.pdf_url:
        return None
    os.makedirs(folder, exist_ok=True)
    safe_id = cand.arxiv_id or re.sub(r"[^A-Za-z0-9._-]", "_", cand.paper_id.split("/")[-1])
    pdf_path = f"{folder}/{safe_id}.pdf"
    for attempt in range(max_retries + 1):
        try:
            if "arxiv.org" in cand.pdf_url:  # zelfde beleefdheidsregel als voor de API
                time.sleep(max(0.0, PDF_DELAY_SECONDS - (time.time() - _last_pdf_request)))
                _last_pdf_request = time.time()
            response = requests.get(cand.pdf_url, timeout=60, headers={"User-Agent": "thesis-research-agent/1.0"})
            response.raise_for_status()
            if not response.content.startswith(b"%PDF"):
                print(f"    Geen PDF achter {cand.pdf_url} (wellicht een uitgeverspagina), val terug op abstract.")
                return None
            with open(pdf_path, "wb") as f:
                f.write(response.content)
            return extract_text_from_pdf(pdf_path)
        except Exception as e:
            if attempt < max_retries:
                time.sleep(5 * (attempt + 1))
            else:
                print(f"    Kon volledige tekst niet ophalen voor {cand.title} ({e}).")
                return None


# ---------------------------------------------------------
# Deterministische controles tegen de brontekst (geen LLM)
# ---------------------------------------------------------

def _norm_source(text: str) -> str:
    """Normaliseert PDF-tekst en citaten zodat een letterlijk citaat ook gevonden wordt als de PDF-
    extractie het anders opmaakt: ligaturen (ﬁ -> fi), afbreekstreepjes aan regeleinden, typografische
    aanhalingstekens en streepjes, witruimte."""
    text = unicodedata.normalize("NFKC", text or "")
    text = re.sub(r"-\s*\n\s*", "", text)
    text = text.translate(str.maketrans({"“": '"', "”": '"', "‘": "'", "’": "'",
                                         "–": "-", "—": "-", "−": "-"}))
    return " ".join(text.lower().split())


def verify_quotes(quotes: list[str], source_text: str) -> tuple[list[str], list[str]]:
    """Een citaat blijft enkel als het LETTERLIJK in de brontekst staat. Weglatingen ("...") zijn
    toegestaan: elk stuk moet dan in volgorde voorkomen. Geeft (behouden, verwijderd)."""
    src = _norm_source(source_text)
    kept, removed = [], []
    for q in quotes or []:
        parts = [p.strip(" \"'") for p in re.split(r"\.\.\.|…", _norm_source(q)) if p.strip(" \"'")]
        pos, ok = 0, bool(parts)
        for part in parts:
            if len(part) < 8:          # te kort om iets te bewijzen
                continue
            idx = src.find(part, pos)
            if idx < 0:
                ok = False
                break
            pos = idx + len(part)
        (kept if ok else removed).append(q)
    return kept, removed


_NUMBER_RE = re.compile(r"\d+(?:[.,]\d+)?")


def verify_key_numbers(key_numbers: list[dict], source_text: str) -> tuple[list[dict], list[dict]]:
    """Een kerncijfer blijft enkel als elk getal in 'value' ook in de brontekst voorkomt (de BETEKENIS
    ervan controleert de hallucinatiecheck). Geeft (behouden, verwijderd)."""
    src = _norm_source(source_text)
    kept, removed = [], []
    for kn in key_numbers or []:
        numbers = _NUMBER_RE.findall(str(kn.get("value", "")))
        ok = bool(numbers) and all(
            re.search(rf"(?<![\d.]){re.escape(n)}(?![\d])", src) or
            re.search(rf"(?<![\d.]){re.escape(n.replace('.', ','))}(?![\d])", src)
            for n in numbers)
        (kept if ok else removed).append(kn)
    return kept, removed


# ---------------------------------------------------------
# Gestructureerde extractie + volledigheidscheck
# ---------------------------------------------------------

STRUCTURED_EXTRACTION_PROMPT = f"""Je bent een academische onderzoeksassistent die een grondige,
gestructureerde extractie maakt van een wetenschappelijk paper, als bouwsteen voor een literatuurstudie
EN als bewijsmateriaal waarop later hypotheses gebouwd worden.

Je krijgt de titel en de volledige tekst (of een groot deel ervan, of enkel de abstract). Vul elk veld
zo concreet en volledig mogelijk in, in het Engels:
- "research_question": het specifieke probleem/de vraag van het paper en waarom het ertoe doet
  (4-8 zinnen).
- "methodology": de aanpak: welk soort model/algoritme/systeem, welke kernidee, welke varianten
  (4-8 zinnen; concreet, niet "ze gebruiken machine learning").
- "experimental_setup": datasets (naam, grootte), baselines waarmee vergeleken wordt, metrieken,
  belangrijke instellingen (hardware, aantal runs/seeds) (3-8 zinnen).
- "results": de concrete bevindingen MET exacte cijfers zoals in de tekst ("verbetert met 12%, van
  0.71 naar 0.83", niet "verbetert de score") (4-8 zinnen).
- "limitations": beperkingen/open vragen die de auteurs ZELF noemen (2-6 zinnen), anders
  "{NOT_MENTIONED}".
- "key_numbers": de belangrijkste kwantitatieve resultaten als lijst objecten
  {{"metric": "...", "value": "...", "condition": "..."}} -- "value" EXACT zoals in de tekst (bv. "83.2%",
  "0.71", "12 ms"), "condition" = de dataset/methode/instelling waarvoor het geldt. Hoogstens 10.
- "quotes": 1-3 korte citaten (max 25 woorden), WOORD VOOR WOORD overgenomen uit de tekst.

REGELS:
- Gebruik UITSLUITEND wat in de gegeven tekst staat. Verzin geen cijfers, methodes of claims.
- Staat iets niet in de tekst, schrijf dan "{NOT_MENTIONED}" (bij lijsten: een lege lijst). Gokken is
  erger dan iets leeg laten.
- Citaten en waarden in "key_numbers" worden achteraf AUTOMATISCH letterlijk tegen de brontekst
  gecontroleerd; wat er niet exact in staat, wordt geschrapt.
- Is de tekst ingekort ('[TEKST INGEKORT WEGENS LENGTE]'), gebruik dan enkel wat je kreeg.

Antwoord UITSLUITEND met geldige JSON met precies deze sleutels:
{{"research_question": "...", "methodology": "...", "experimental_setup": "...", "results": "...",
  "limitations": "...", "key_numbers": [...], "quotes": [...]}}"""


def _json_call(client_, model: str, system: str, user: str, base_tokens: int, max_retries: int = 2) -> dict:
    """JSON-aanroep met oplopend budget bij een afgekapt/leeg antwoord (zie de toelichting bij
    summarize_paper() over reasoning-modellen) en een nieuwe poging bij ongeldige JSON."""
    last_error = None
    for attempt in range(max_retries + 1):
        try:
            response = client_.chat.completions.create(
                model=model, max_tokens=base_tokens + attempt * base_tokens,
                response_format={"type": "json_object"},
                messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
            )
            choice = response.choices[0]
            if choice.finish_reason == "length" or not choice.message.content:
                raise ValueError("afgekapt of leeg antwoord")
            return json.loads(choice.message.content)
        except Exception as e:  # netwerk/API-fout, afkapping of ongeldige JSON
            last_error = e
            print(f"    JSON-aanroep poging {attempt + 1}/{max_retries + 1} mislukt ({e}), opnieuw...")
            time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"JSON-aanroep definitief mislukt: {last_error}")


def _clean_extraction(raw: dict) -> dict:
    out = {f: str(raw.get(f) or NOT_MENTIONED).strip() for f in TEXT_FIELDS}
    out["key_numbers"] = [kn for kn in (raw.get("key_numbers") or [])
                          if isinstance(kn, dict) and kn.get("value") not in (None, "")][:10]
    out["quotes"] = [str(q).strip() for q in (raw.get("quotes") or []) if str(q).strip()][:3]
    return out


def _is_not_mentioned(text: str) -> bool:
    return NOT_MENTIONED.lower() in text.lower() or text.lower().startswith("niet vermeld")


def extract_structured(title: str, source_text: str, feedback: str | None = None) -> dict:
    user = f"Titel: {title}\n\nTekst:\n{source_text}"
    if feedback:
        user += (f"\n\nFEEDBACK OP EEN VORIGE EXTRACTIE VAN DIT PAPER (een aparte controle vond deze "
                 f"problemen; los ze op en blijf strikt bij de tekst):\n{feedback}")
    return _clean_extraction(_json_call(client, MODEL, STRUCTURED_EXTRACTION_PROMPT, user, base_tokens=3000))


FIELD_COMPLETION_PROMPT = f"""Je vult ÉÉN veld van een gestructureerde paper-extractie aan dat te
beknopt was. Schrijf in het Engels 4-8 concrete zinnen, UITSLUITEND op basis van de gegeven tekst, met
exacte cijfers waar de tekst ze geeft. Staat er echt niets over in de tekst, antwoord dan
"{NOT_MENTIONED}". Antwoord als JSON: {{"text": "..."}}"""

FIELD_DESCRIPTIONS = {
    "research_question": "de onderzoeksvraag/probleemstelling en de motivatie",
    "methodology": "de methode/aanpak: model, algoritme of systeem, kernidee, varianten",
    "experimental_setup": "de experimentele opzet: datasets, baselines, metrieken, instellingen",
    "results": "de concrete resultaten met exacte cijfers",
    "limitations": "de beperkingen die de auteurs zelf noemen",
}


def complete_short_fields(title: str, source_text: str, extraction: dict) -> list[str]:
    """Vraagt elk te kort tekstveld apart opnieuw (meer budget en focus voor dat ene onderdeel).
    Wijzigt 'extraction' ter plaatse; geeft de aangevulde velden terug."""
    completed = []
    for f in TEXT_FIELDS:
        text = extraction[f]
        if _is_not_mentioned(text) or len(text.split()) >= MIN_FIELD_WORDS:
            continue
        try:
            raw = _json_call(client, MODEL, FIELD_COMPLETION_PROMPT,
                             f"Titel: {title}\nVeld: {f} ({FIELD_DESCRIPTIONS[f]})\nHuidige (te beknopte) tekst: "
                             f"{text}\n\nTekst van het paper:\n{source_text}", base_tokens=1200)
            new = str(raw.get("text") or "").strip()
            if new and len(new.split()) > len(text.split()):
                extraction[f] = new
                completed.append(f)
        except RuntimeError:
            pass  # aanvullen is een verbetering, geen vereiste
    return completed


def render_extraction(extraction: dict) -> str:
    """Leesbare tekstvorm van de extractie voor de schrijfprompts (zelfde rol als de vroegere 'summary')."""
    lines = [f"RESEARCH QUESTION: {extraction['research_question']}", "",
             f"METHODOLOGY: {extraction['methodology']}", "",
             f"EXPERIMENTAL SETUP: {extraction['experimental_setup']}", "",
             f"RESULTS: {extraction['results']}", ""]
    if extraction["key_numbers"]:
        lines.append("KEY NUMBERS (verified to appear in the paper):")
        lines += [f"- {kn.get('metric', '?')}: {kn['value']}" + (f" ({kn['condition']})" if kn.get("condition") else "")
                  for kn in extraction["key_numbers"]]
        lines.append("")
    lines.append(f"LIMITATIONS: {extraction['limitations']}")
    if extraction["quotes"]:
        lines += ["", "QUOTES (verified verbatim):"] + [f'- "{q}"' for q in extraction["quotes"]]
    return "\n".join(lines)


def extraction_word_count(extraction: dict) -> int:
    return sum(len(extraction[f].split()) for f in TEXT_FIELDS if not _is_not_mentioned(extraction[f]))


# ---------------------------------------------------------
# Gestructureerde hallucinatiecheck + herstellus
# ---------------------------------------------------------

STRUCTURED_CHECK_PROMPT = """Je controleert een gestructureerde extractie van een wetenschappelijk
paper tegen de brontekst. Zoek INHOUDELIJKE problemen: een claim, methode-detail, dataset of cijfer
(ook in "key_numbers", inclusief de "condition") dat niet in de tekst staat of er niet duidelijk uit
volgt; een eigenschap die aan het verkeerde onderdeel/de verkeerde methode wordt toegeschreven; een
voorzichtige claim die te stellig wordt weergegeven. Citaten hoef je NIET te controleren (dat gebeurt
automatisch). Kleine herformuleringen die de betekenis behouden zijn GEEN probleem; meld enkel echte
fouten, elk concreet.

Antwoord UITSLUITEND met JSON:
{"content_issues": [{"field": "...", "claim": "... (de betwiste passage)", "problem": "... (wat er mis is
volgens de brontekst)"}]}
Lege lijst als er geen problemen zijn."""


def check_extraction(source_text: str, extraction: dict) -> list[dict]:
    payload = {k: extraction[k] for k in TEXT_FIELDS + ["key_numbers"]}
    raw = _json_call(client_hallucination, MODEL_HALLUCINATION, STRUCTURED_CHECK_PROMPT,
                     f"BRONTEKST:\n{source_text}\n\nEXTRACTIE:\n{json.dumps(payload, ensure_ascii=False, indent=1)}",
                     base_tokens=1500)
    return [i for i in (raw.get("content_issues") or []) if isinstance(i, dict) and i.get("claim")]


def _issues_feedback(issues: list[dict]) -> str:
    return "\n".join(f"- [{i.get('field', '?')}] \"{i.get('claim')}\": {i.get('problem', '')}" for i in issues)


def extract_with_verification(title: str, source_text: str) -> dict:
    """De volledige, betrouwbare extractie van één paper:
    extractie -> te korte velden aanvullen -> citaten/cijfers deterministisch controleren ->
    hallucinatiecheck -> bij problemen opnieuw extraheren MET die problemen als feedback (max.
    MAX_REPAIR_ROUNDS) -> de ronde met de minste problemen wint. Blijven er problemen over, dan is het
    paper niet betrouwbaar (wordt niet gebruikt als basis voor hypotheses)."""
    feedback, best, initial_issue_count = None, None, None
    quotes_removed, numbers_removed, fields_completed = [], [], []
    for round_no in range(MAX_REPAIR_ROUNDS + 1):
        extraction = extract_structured(title, source_text, feedback)
        fields_completed = complete_short_fields(title, source_text, extraction)
        extraction["quotes"], quotes_removed = verify_quotes(extraction["quotes"], source_text)
        extraction["key_numbers"], numbers_removed = verify_key_numbers(extraction["key_numbers"], source_text)
        issues = check_extraction(source_text, extraction)
        if initial_issue_count is None:
            initial_issue_count = len(issues)
        if best is None or len(issues) < len(best["issues"]):
            best = {"extraction": extraction, "issues": issues, "round": round_no,
                    "quotes_removed": quotes_removed, "numbers_removed": numbers_removed,
                    "fields_completed": fields_completed}
        if not issues:
            break
        print(f"    {len(issues)} inhoudelijk(e) probleem/problemen gevonden"
              + (", herstelronde volgt..." if round_no < MAX_REPAIR_ROUNDS else ", geen herstelrondes meer."))
        feedback = _issues_feedback(issues)
    return {
        "extraction": best["extraction"],
        "reliability": {
            "reliable": not best["issues"],
            "initial_issues": initial_issue_count,
            "issues_remaining": best["issues"],
            "repair_rounds": best["round"],
            "quotes_removed": best["quotes_removed"],
            "numbers_removed": best["numbers_removed"],
            "fields_completed": best["fields_completed"],
        },
    }


# ---------------------------------------------------------
# Opslaan van resultaten
# ---------------------------------------------------------

def save_results(topic: str, results: list[dict], folder: str = paths.PAPERS):
    os.makedirs(folder, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = paths.safe_filename(topic)   # ook subonderwerptitels van het LLM (bv. met ":")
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