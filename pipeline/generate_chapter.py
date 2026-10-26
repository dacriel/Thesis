import os
import sys
import json
import glob

# Zie interpretation/interpret_results.py voor waarom dit nodig is: de Windows-
# console-encoding kan anders crashen op bepaalde Unicode-tekens in AI-tekst.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from literature_chapter import (
    load_results,
    usable_papers,
    format_authoryear,
    format_paper_block,
    format_references,
    save_chapter,
)
from generate_outline import find_latest_outline, load_outline
from run_chapter_pipeline import call_with_retry

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from llm_providers import get_client_and_model  # noqa: E402

# Zie llm_providers.py: welke provider/model de "literature_chapter_writing"
# -stap gebruikt, staat daar centraal ingesteld -- dit is de daadwerkelijke
# schrijfstap (write_full_chapter() en de subsectie-/synthese-functies erin).
client, MODEL = get_client_and_model("literature_chapter_writing")

# ---------------------------------------------------------
# STAP 1: De per-subsectie resultaten van run_chapter_pipeline.py inladen
# ---------------------------------------------------------

def find_chapter_output_folder(main_topic: str, base_output_folder: str = "data/papers") -> str:
    safe_topic = main_topic.replace(" ", "_").replace("/", "_")
    folder = os.path.join(base_output_folder, safe_topic)
    if not os.path.isdir(folder):
        raise FileNotFoundError(
            f"Geen output-map '{folder}' gevonden. Draai eerst run_chapter_pipeline.py "
            f"voor onderwerp '{main_topic}'."
        )
    return folder


def find_subsection_file(folder: str, subsection_title: str) -> str:
    safe_title = subsection_title.replace(" ", "_").replace("/", "_")
    files = glob.glob(os.path.join(folder, f"{safe_title}_*.json"))
    if not files:
        raise FileNotFoundError(
            f"Geen resultaatbestand gevonden voor subonderwerp '{subsection_title}' in '{folder}'."
        )
    return max(files, key=os.path.getmtime)


def load_chapter_data(outline: dict, base_output_folder: str = "data/papers") -> list[dict]:
    """
    Voor elk subonderwerp uit de outline (in volgorde): het bijhorende
    resultaatbestand van run_chapter_pipeline.py inladen en er de bruikbare
    papers uit filteren (hergebruikt usable_papers() uit literature_chapter.py).
    """
    folder = find_chapter_output_folder(outline["main_topic"], base_output_folder)
    subsections = sorted(outline["subsections"], key=lambda s: s["order"])

    chapter_data = []
    for sub in subsections:
        filepath = find_subsection_file(folder, sub["title"])
        results = load_results(filepath)
        papers = usable_papers(results)
        if not papers:
            # Sinds 26 okt 2026: geen sectie "no usable papers were found" meer in het hoofdstuk; een
            # subonderwerp zonder bruikbare papers (ook na extra zoekopdrachten) vervalt gewoon. Dit
            # staat geregistreerd in de paper-index ("subsections" -> "dropped").
            print(f"  Subonderwerp '{sub['title']}' vervalt: geen bruikbare papers.")
            continue
        chapter_data.append({"order": sub["order"], "title": sub["title"], "papers": papers})

    return chapter_data


# ---------------------------------------------------------
# STAP 2: Papers dedupliceren over subsecties heen
# ---------------------------------------------------------
# Dankzij de gedeelde cache in run_chapter_pipeline.py kan hetzelfde paper
# (zelfde arxiv_id) in meerdere subsectie-bestanden voorkomen, met exact
# dezelfde extractie. We houden bij in welke subsecties elk uniek paper
# gebruikt wordt, zodat de eindredacteur-pass (stap 4) daar cross-verwijzingen
# voor kan toevoegen in plaats van de bespreking te herhalen.

def build_paper_registry(chapter_data: list[dict]) -> dict:
    """arxiv_id -> {"paper": ..., "sections": [subsectie-titels]}"""
    registry: dict = {}
    for sub in chapter_data:
        for paper in sub["papers"]:
            paper_id = paper.get("paper_id") or paper["arxiv_id"]
            entry = registry.setdefault(paper_id, {"paper": paper, "sections": []})
            entry["sections"].append(sub["title"])
    return registry


def extract_content_warning(hallucination_check: str | None) -> str | None:
    """
    Haalt enkel de INHOUDELIJKE waarschuwing uit een hallucination_check-tekst (van
    check_hallucination() in literature_study.py), indien de pipeline daar al
    content-problemen signaleerde. Citaat-only issues worden bewust genegeerd: die
    gaan meestal over niet-woordelijke parafrases en zeggen weinig over de
    betrouwbaarheid van de onderliggende claims/cijfers — die als hint meegeven zou
    het signaal vooral verwateren, aangezien bijna elk paper wel een citaat heeft dat
    niet 100% woordelijk overeenkomt.
    """
    if not hallucination_check:
        return None
    if "INHOUDELIJK OORDEEL: PROBLEMEN GEVONDEN" not in hallucination_check:
        return None

    marker = "INHOUDELIJKE DETAILS:"
    start = hallucination_check.find(marker)
    if start == -1:
        return None
    start += len(marker)
    end = hallucination_check.find("CITATEN OORDEEL:", start)
    details = hallucination_check[start:end if end != -1 else None].strip()
    return details or None


def remaining_issues_warning(reliability: dict | None) -> str | None:
    """Sinds 26 okt 2026: problemen die NA de herstellus van de extractie overbleven (zie
    literature_study.extract_with_verification()). Opgeloste problemen geven geen waarschuwing meer."""
    if not reliability or reliability.get("reliable", True):
        return None
    issues = reliability.get("issues_remaining") or []
    return "; ".join(f"\"{i.get('claim')}\" ({i.get('problem', '')})" for i in issues) or None


def format_papers_block(papers: list[dict]) -> str:
    blocks = []
    for i, paper in enumerate(papers, start=1):
        block = format_paper_block(i, paper)
        if paper.get("reliability") is not None:
            warning = remaining_issues_warning(paper["reliability"])
        else:  # papers uit runs van vóór 26 okt 2026 (vrije-tekst-hallucinatiecheck)
            warning = extract_content_warning(paper.get("hallucination_check"))
        if warning:
            block += (
                f"\nLET OP — de kwaliteitscontrole van de pipeline vond mogelijke "
                f"onnauwkeurigheden in de extractie van dit paper: \"{warning}\"\n"
                f"Gebruik voor de betwiste claim(s)/cijfer(s) voorzichtigere "
                f"formuleringen (bv. \"de auteurs rapporteren...\", \"volgens deze "
                f"extractie...\") in plaats van ze als onbetwist feit te presenteren. "
                f"De rest van dit paper mag je met normale stelligheid bespreken.\n"
            )
        blocks.append(block)
    return "\n\n".join(blocks)


def describe_overlapping_papers(registry: dict) -> str:
    overlaps = [entry for entry in registry.values() if len(entry["sections"]) > 1]
    if not overlaps:
        return "Geen enkel paper komt in meerdere subsecties voor."

    lines = ["Papers die in meerdere subsecties voorkomen (voeg hier cross-verwijzingen toe):"]
    for entry in overlaps:
        paper = entry["paper"]
        authoryear = format_authoryear(paper.get("authors", []), paper.get("published_year"))
        lines.append(f"- {paper['title']} {authoryear} -> subsecties: {', '.join(entry['sections'])}")
    return "\n".join(lines)


# ---------------------------------------------------------
# STAP 3: PASS 1 — elke subsectie apart laten schrijven
# ---------------------------------------------------------
# Elke subsectie krijgt zijn eigen call en zijn eigen tokenbudget, zodat het
# model niet impliciet lengte/diepte moet verdelen over alle subsecties samen
# (wat bij één grote call tot te beknopte secties leidde).

SUBSECTION_SYSTEM_PROMPT = """Je bent een academische onderzoeksassistent die één
subsectie schrijft van een groter literatuurstudie-hoofdstuk voor een masterproef/thesis.

Je krijgt een breed hoofdonderwerp, de titel van dit specifieke subonderwerp, en de
gestructureerde extracties (onderzoeksvraag, methodologie, experimentele opzet, resultaten,
kerncijfers, beperkingen, citaten) van de papers die voor dit subonderwerp relevant bevonden
zijn. De KEY NUMBERS en QUOTES zijn automatisch gecontroleerd: ze staan letterlijk in het paper
en zijn dus de meest betrouwbare cijfers om te gebruiken.

Je taak: schrijf een korte, kwalitatieve literatuurbespreking van DEZE ENE subsectie
(niet van het volledige hoofdstuk):
- Behandel de gegeven papers thematisch: overeenkomsten, verschillen, evoluties in de
  aanpak. Vergelijk methodologieën en resultaten waar relevant.
- Elk paper verdient een grondige bespreking: het specifieke probleem/de aanpak, de
  concrete methode/architectuur/dataset, en concrete resultaten (cijfers, scores,
  percentages) indien deze in de extractie vermeld staan — gebruik ze letterlijk
  (bv. "een macro-F1 score van 0.55") in plaats van vaag te blijven ("goede resultaten").
- Reken op ongeveer 150-250 woorden per besproken paper.
- Sluit af met 1-2 zinnen die de kernboodschap of de beperkingen/hiaten van deze
  subsectie benoemen.

BELANGRIJKE REGELS:
- Gebruik UITSLUITEND informatie uit de gegeven extracties. Verzin geen cijfers,
  resultaten of claims die niet expliciet vermeld worden.
- Verwijs naar een paper met de gegeven "Cite as"-notatie, bv. (Sun et al., 2023).
- Citeer spaarzaam en enkel de letterlijke citaten die je hebt gekregen, tussen
  aanhalingstekens, met bronvermelding.
- Als er geen bruikbare papers gegeven zijn, schrijf dan enkel één eerlijke zin die
  dat vermeldt — verzin geen inhoud.
- Als bij een paper een "LET OP"-waarschuwing staat over onnauwkeurigheden die na een
  herstelpoging in de extractie overbleven: laat die specifieke betwiste claim(s)/cijfer(s)
  bij voorkeur weg, of gebruik er voorzichtigere formuleringen voor (bv. "de auteurs rapporteren...", "volgens deze
  extractie...") in plaats van ze als onbetwist feit te brengen. De rest van dat
  paper mag je gewoon met normale stelligheid bespreken.
- Schrijf in het Engels, in academische, vloeiende stijl: doorlopende tekst in
  alinea's, GEEN bullet points.
- BELANGRIJK — dit is een subsectie, geen los hoofdstuk: voeg ZELF GEEN titel of
  tussenkopjes toe (geen #, ##, ### markdown-headers, geen apart kopje per paper).
  Schrijf gewoon doorlopende prozatekst in alinea's; de sectietitel wordt achteraf
  automatisch toegevoegd door de eindredacteur.
"""


def write_subsection_content(main_topic: str, subsection: dict, papers: list[dict],
                              model: str = MODEL, max_retries: int = 3) -> str:
    if not papers:
        return "No usable papers were found for this subtopic."

    user_prompt = f"""Breed hoofdonderwerp: {main_topic}
Subonderwerp van deze sectie: {subsection['title']}

Papers voor deze subsectie:

{format_papers_block(papers)}"""

    # call_with_retry() vangt enkel EXCEPTIES op (netwerk/API-fouten), niet een
    # succesvol-maar-leeg/afgekapt antwoord -- zie literature_study.py voor
    # waarom dat sinds Kimi K2.6 (reasoning-model, verbruikt onzichtbare
    # 'reasoning_tokens' uit hetzelfde budget) een reëel risico is. Daarom hier
    # zelf op finish_reason == "length" controleren, met oplopend budget.
    for attempt in range(max_retries + 1):
        response = call_with_retry(
            client.chat.completions.create,
            model=model,
            max_tokens=5000 + attempt * 5000,
            messages=[
                {"role": "system", "content": SUBSECTION_SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
        )
        text = response.choices[0].message.content
        truncated = response.choices[0].finish_reason == "length"
        if text and not truncated:
            return text.strip()
        print(f"    write_subsection_content(): {'afgekapt' if truncated else 'leeg'} antwoord "
              f"(poging {attempt + 1}/{max_retries + 1}), probeer opnieuw met groter budget...")
    return "(Kon geen inhoud genereren voor deze subsectie -- model bleef leeg/afgekapt antwoorden.)"


def write_all_subsections(main_topic: str, chapter_data: list[dict],
                           model: str = MODEL) -> list[dict]:
    written = []
    for sub in chapter_data:
        print(f"  Subsectie schrijven: {sub['title']} ({len(sub['papers'])} papers)...")
        text = write_subsection_content(main_topic, sub, sub["papers"], model=model)
        written.append({"order": sub["order"], "title": sub["title"], "text": text})
    return written


# ---------------------------------------------------------
# STAP 4: PASS 2 — enkel inleiding + synthese schrijven
# ---------------------------------------------------------
# BELANGRIJK: dit model krijgt de subsectie-teksten enkel als CONTEXT en mag ze
# niet herschrijven/overnemen. Eerdere versie liet een "eindredacteur"-model de
# volledige subsecties opnieuw samenvoegen/herformuleren — in de praktijk bleek
# dat de subsectie-inhoud daarbij alsnog fors werd ingekort (een subsectie van
# 253 woorden werd herleid tot 83 woorden), ondanks expliciete instructies om dat
# niet te doen. Om dat harde te vermijden wordt de rest van het hoofdstuk nu
# LETTERLIJK, in Python, samengevoegd (zie assemble_chapter) — het model levert
# enkel titel + inleiding + synthese, en raakt de subsectie-teksten nooit aan.

INTRO_SYNTHESIS_SYSTEM_PROMPT = """Je bent een academische eindredacteur die de
titel, inleiding en afsluitende synthese schrijft voor een literatuurstudie-hoofdstuk
waarvan de subsecties AL VOLLEDIG geschreven zijn.

Je krijgt het brede hoofdonderwerp, de reeds geschreven subsecties (uitsluitend als
CONTEXT — je mag en hoeft ze niet te herschrijven of over te nemen in je antwoord) en
een lijst van papers die in meerdere subsecties voorkomen.

Schrijf:
1. Een korte, aantrekkelijke hoofdtitel voor het hoofdstuk.
2. Een inleiding (1 alinea) die het brede onderwerp kadert en aangeeft hoe het
   hoofdstuk is opgebouwd (welke subsecties, in welke volgorde).
3. Een afsluitende synthese (1-2 alinea's) die de subsecties met elkaar verbindt:
   welke gemeenschappelijke inzichten, spanningen of hiaten vallen op over het hele
   brede onderwerp heen, en welke open vragen blijven er? Vermeld hier ook expliciet
   wanneer eenzelfde paper in meerdere subsecties centraal staat, en waarom dat
   betekenisvol is.

BELANGRIJKE REGELS:
- Gebruik uitsluitend informatie die in de gegeven subsecties staat. Verzin geen
  nieuwe cijfers, resultaten of claims.
- Schrijf in het Engels, in academische, vloeiende stijl.
- Antwoord UITSLUITEND met geldige JSON, in dit exacte formaat, zonder extra tekst of
  markdown-codeblok eromheen:

{"title": "...", "intro": "...", "synthesis": "..."}
"""


def write_intro_and_synthesis(outline: dict, subsection_texts: list[dict], registry: dict,
                               model: str = MODEL, max_retries: int = 2) -> dict:
    subsections_block = "\n\n".join(
        f"### {sub['title']}\n\n{sub['text']}" for sub in subsection_texts
    )
    overlap_info = describe_overlapping_papers(registry)

    user_prompt = f"""Breed hoofdonderwerp: {outline['main_topic']}

{overlap_info}

Reeds geschreven subsecties, in volgorde (enkel ter context):

{subsections_block}"""

    # Zie write_subsection_content() hierboven: finish_reason == "length" apart
    # controleren, NIET enkel vertrouwen op json.loads() dat vanzelf faalt bij
    # afgekapte JSON -- dat faalt dan wel, maar zonder de duidelijke, gerichte
    # foutmelding/retry die we hier willen (en een LEEG antwoord geeft
    # json.loads() een verwarrende foutmelding, geen duidelijk signaal).
    for attempt in range(max_retries + 1):
        response = call_with_retry(
            client.chat.completions.create,
            model=model,
            max_tokens=2800 + attempt * 2000,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": INTRO_SYNTHESIS_SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
        )
        text = response.choices[0].message.content
        truncated = response.choices[0].finish_reason == "length"
        if text and not truncated:
            return json.loads(text)
        print(f"    write_intro_and_synthesis(): {'afgekapt' if truncated else 'leeg'} antwoord "
              f"(poging {attempt + 1}/{max_retries + 1}), probeer opnieuw met groter budget...")
    raise RuntimeError("write_intro_and_synthesis(): model bleef leeg/afgekapt antwoorden na meerdere pogingen.")


def assemble_chapter(subsection_texts: list[dict], meta: dict) -> str:
    """Voegt titel + inleiding + subsecties (LETTERLIJK, ongewijzigd) + synthese
    samen in Python — geen LLM-stap die de subsectie-inhoud opnieuw kan inkorten."""
    parts = [f"# {meta['title']}", "", meta["intro"]]
    for sub in subsection_texts:
        parts.append("")
        parts.append(f"## {sub['title']}")
        parts.append("")
        parts.append(sub["text"])
    parts.append("")
    parts.append(meta["synthesis"])
    return "\n".join(parts)


# ---------------------------------------------------------
# Bewijstabel voor het onderzoeksprogramma (26 okt 2026)
# ---------------------------------------------------------
# Het onderzoeksprogramma kreeg vroeger enkel de hoofdstuktekst, en bouwde zo een deelhypothese op
# een niet-peer-reviewed preprint waarvan de extractie door de hallucinatiecheck gemarkeerd was.
# De bewijstabel geeft per paper expliciet de signalen die nodig zijn om een bron te wegen; het
# programma mag enkel op "reliable" papers steunen (deterministisch gecontroleerd, zie
# research_design/formulate_research_programme.py).

def build_evidence_table(registry: dict) -> list[dict]:
    table = []
    for paper_id, entry in registry.items():
        paper = entry["paper"]
        pub = paper.get("publication_check") or {}
        rel = paper.get("reliability")
        extraction = paper.get("extraction") or {}
        table.append({
            "cite_as": format_authoryear(paper.get("authors", []), paper.get("published_year")),
            "title": paper["title"],
            "year": paper.get("published_year"),
            "paper_id": paper_id,
            "subsections": entry["sections"],
            "peer_reviewed": bool(pub.get("is_likely_peer_reviewed")),
            "venue": pub.get("venue"),
            "cited_by_count": pub.get("cited_by_count"),
            "full_text_read": paper.get("full_text_extracted", False),
            # Papers uit runs van vóór 26 okt 2026 hebben geen reliability-label: niet betrouwbaar
            # verklaard, dus ook niet als betrouwbaar gebruikt.
            "reliable": bool(rel and rel.get("reliable")),
            "unresolved_issues": [i.get("claim") for i in ((rel or {}).get("issues_remaining") or [])],
            "relevance": (paper.get("relevance") or {}).get("score"),
            "methodology": extraction.get("methodology"),
            "results": extraction.get("results"),
            "key_numbers": extraction.get("key_numbers", []),
            "limitations": extraction.get("limitations"),
        })
    return table


def save_evidence_table(chapter_path: str, table: list[dict]) -> str:
    """Naast het hoofdstuk: <hoofdstuk>_evidence.json (wordt NIET opgepikt als hoofdstuk, want .json)."""
    path = os.path.splitext(chapter_path)[0] + "_evidence.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(table, f, indent=2, ensure_ascii=False)
    print(f"Bewijstabel opgeslagen in: {path}")
    return path


# ---------------------------------------------------------
# Beide passes samen
# ---------------------------------------------------------

def write_full_chapter(outline: dict, chapter_data: list[dict], registry: dict,
                        model: str = MODEL) -> str:
    """
    Two-pass aanpak:
    1. Elke subsectie wordt apart geschreven (eigen call, eigen tokenbudget — meer
       ruimte voor diepgang per subsectie in plaats van concurrentie om lengte).
    2. Een aparte call schrijft ENKEL titel + inleiding + synthese; de subsectie-
       teksten zelf worden ongewijzigd overgenomen (assemble_chapter), zodat de
       diepgang uit pass 1 niet alsnog verloren gaat bij het samenvoegen.
    """
    print("\n--- PASS 1: subsecties apart schrijven ---")
    subsection_texts = write_all_subsections(outline["main_topic"], chapter_data, model=model)

    print("\n--- PASS 2: titel, inleiding en synthese schrijven ---")
    meta = write_intro_and_synthesis(outline, subsection_texts, registry, model=model)

    return assemble_chapter(subsection_texts, meta)


# ---------------------------------------------------------
# Alles samen
# ---------------------------------------------------------

if __name__ == "__main__":
    outline_file = find_latest_outline()
    print(f"Outline inladen uit: {outline_file}")

    outline = load_outline(outline_file)
    print(f"Hoofdonderwerp: {outline['main_topic']}")

    chapter_data = load_chapter_data(outline)
    registry = build_paper_registry(chapter_data)

    print(f"{len(registry)} unieke bruikbare papers gevonden over {len(chapter_data)} subsecties.")

    if not registry:
        print("Geen bruikbare papers gevonden. Draai eerst run_chapter_pipeline.py.")
    else:
        chapter_text = write_full_chapter(outline, chapter_data, registry)

        unique_papers = [entry["paper"] for entry in registry.values()]
        references = format_references(unique_papers)
        full_chapter = f"{chapter_text}\n\n{references}\n"

        print("\n" + "=" * 80)
        print(full_chapter)

        chapter_path = save_chapter(outline["main_topic"], full_chapter, folder="data/chapters")
        save_evidence_table(chapter_path, build_evidence_table(registry))
