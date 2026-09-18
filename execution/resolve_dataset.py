import os
import sys
import json
import time
import urllib.request
from dotenv import load_dotenv
from huggingface_hub import HfApi

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from llm_providers import get_client_and_model  # noqa: E402

load_dotenv()

# Zie llm_providers.py: welke provider/model de "dataset_resolution"-stap
# gebruikt, staat daar centraal ingesteld.
client, MODEL = get_client_and_model("dataset_resolution")
hf_api = HfApi()
DATA_FILE_EXTENSIONS = (".json", ".jsonl", ".csv", ".parquet", ".txt")

# ---------------------------------------------------------
# Waarom dit een APARTE stap is, vóór de code-generatie
# ---------------------------------------------------------
# generate_experiment_code() (in execute_experiment.py) vroeg het taalmodel eerder
# rechtstreeks om code te schrijven die "een echte dataset ophaalt" — zonder dat het
# model ooit bevestigd had dat de URL die het daarbij verzon ook echt bestaat. In de
# praktijk leidde dat tot een placeholder-URL ("...") die voorspelbaar faalde.
#
# Deze module lost dat op zoals discover_dataset.py dat eerder deed (zie
# archive/experiment/): ECHT zoeken en verifiëren via de Hugging Face Hub API
# (list_datasets/list_repo_files, met een HEAD-request als laatste check) VOOR er
# ooit code geschreven wordt — de code-generator krijgt daarna enkel nog een
# concrete, al bevestigde URL, geen giswerk.
#
# Deze module draait buiten de sandbox (in de gewone venv, met dezelfde
# onbeperkte internettoegang als de rest van dit project voor OpenAI-calls) — enkel
# de GEGENEREERDE EXPERIMENT-CODE zelf draait binnen de netwerk-allowlist.


def needs_external_dataset(spec: dict, model: str = MODEL) -> bool:
    """
    Sinds de hypothese/methodologie-herstructurering (zie research_design/
    design_experiment.py) is dit al een BEWUSTE, gevalideerde keuze uit de
    ontwerpstap zelf ("requires_external_dataset" + onderbouwde
    "dataset_justification") — die wordt hier gewoon overgenomen, in plaats van
    het nog eens (goedkoop maar overbodig, en potentieel inconsistent met wat de
    methodologie zelf al besliste) apart aan het model te vragen.

    Voor oudere specificaties (van vóór deze velden bestonden) valt dit terug op
    de originele losse LLM-check, zodat bestaande opgeslagen ontwerpen bruikbaar
    blijven.
    """
    if "requires_external_dataset" in spec:
        return bool(spec["requires_external_dataset"])

    prompt = f"""Onderzoeksvraag: {spec['research_question']}
Rationale: {spec['rationale']}
Geplande stappen: {spec['steps']}

Heeft dit experiment een ECHTE, externe dataset nodig (bv. van Hugging Face) om
zinvol te zijn, in plaats van dat het net zo goed met synthetische/zelfgegenereerde
data kan werken? Antwoord met exact één woord: JA of NEE."""

    response = client.chat.completions.create(
        model=model, max_tokens=5,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content.strip().upper().startswith("JA")


def _generate_search_terms(spec: dict, model: str = MODEL, max_retries: int = 2) -> list[str]:
    prompt = f"""Onderzoeksvraag: {spec['research_question']}
Rationale: {spec['rationale']}

Stel 1 tot 2 korte (max 2 woorden) Hugging Face-stijl zoektermen voor om een
passende dataset te vinden. De zoekfunctie vereist dat ALLE woorden van een term
overeenkomen met de dataset-naam, dus kort en specifiek — geen volzinnen.

Antwoord UITSLUITEND met geldige JSON, zonder extra tekst: {{"search_terms": ["...", "..."]}}"""

    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model, max_tokens=150,
                response_format={"type": "json_object"},
                messages=[{"role": "user", "content": prompt}],
            )
            terms = json.loads(response.choices[0].message.content)["search_terms"]
            if terms:
                return terms
            raise ValueError("Leeg antwoord ontvangen")
        except Exception as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"    Zoektermen genereren mislukt ({e}), probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                return []


def _search_with_fallback(term: str, limit: int = 5) -> list:
    """
    Zelfde query-verbredende fallback als in archive/experiment/discover_dataset.py:
    de HF-zoekfunctie vereist dat alle woorden van de term overeenkomen, dus bij 0
    resultaten wordt het laatste woord laten vallen tot er wel resultaten zijn.
    """
    words = term.split()
    while words:
        current = " ".join(words)
        try:
            results = list(hf_api.list_datasets(search=current, sort="downloads", limit=limit))
        except Exception as e:
            print(f"    Zoekopdracht voor '{current}' mislukt: {e}")
            return []
        if results:
            return results
        if len(words) == 1:
            break
        words = words[:-1]
    return []


NON_DATA_FILENAMES = {"dataset_infos.json", "readme.md", ".gitattributes"}


def _find_data_file(repo_id: str) -> str | None:
    """
    Zoekt in de bestandslijst van een dataset-repo naar een bruikbaar databestand.
    Sluit bekende metadata-/configuratiebestanden expliciet uit (bv.
    dataset_infos.json bevat enkel schema/statistieken, geen echte voorbeelden) —
    een matchende extensie alleen is geen garantie dat het bruikbare data is.
    """
    try:
        files = hf_api.list_repo_files(repo_id, repo_type="dataset")
    except Exception:
        return None

    matches = [
        f for f in files
        if f.lower().endswith(DATA_FILE_EXTENSIONS)
        and f.lower().rsplit("/", 1)[-1] not in NON_DATA_FILENAMES
        and "config" not in f.lower()
    ]
    if not matches:
        return None
    # Kortste pad eerst (meestal het hoofdbestand i.p.v. iets diep in een submap)
    matches.sort(key=len)
    return matches[0]


def _is_relevant_dataset(spec: dict, dataset_id: str, description: str | None,
                          model: str = MODEL) -> bool:
    """
    Snelle relevantiecheck (zelfde stijl als is_relevant() in literature_study.py):
    is deze dataset inhoudelijk relevant voor de onderzoeksvraag, op basis van de
    ECHTE beschrijving — niet enkel omdat de naam toevallig een zoekterm bevat.
    Dit voorkomt gevallen zoals 'detection-datasets/coco' (object-detectie) die
    enkel op het woord 'detection' matchte met een onderwerp over hallucinatie-
    detectie.
    """
    prompt = f"""Onderzoeksvraag: {spec['research_question']}

Kandidaat-dataset: {dataset_id}
Beschrijving: {description or '(geen beschrijving beschikbaar)'}

Is deze dataset INHOUDELIJK relevant voor de onderzoeksvraag — dus niet enkel omdat
de naam toevallig een zoekwoord bevat? Antwoord met exact één woord: JA of NEE."""

    response = client.chat.completions.create(
        model=model, max_tokens=5,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content.strip().upper().startswith("JA")


def _verify_url(url: str, timeout: int = 10) -> bool:
    """
    Bevestigt dat de URL echt bestaat en ophaalbaar is. Draait buiten de sandbox,
    met normale internettoegang — dit is enkel een verificatiestap, geen onderdeel
    van het uiteindelijke experiment zelf.
    """
    try:
        req = urllib.request.Request(url, method="HEAD")
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status == 200
    except Exception:
        return False


def find_real_dataset_file(spec: dict, max_candidates: int = 5) -> dict | None:
    """
    Zoekt een ECHT, bevestigd bestaand databestand op Hugging Face dat past bij de
    specificatie. Geeft bij succes een dict terug met "dataset_id", "filename" en
    een geverifieerde "url" — bij falen None (dan valt de code-generatie terug op
    synthetische data, zoals voorheen).
    """
    print("  Zoektermen afleiden voor dataset-zoekopdracht...")
    search_terms = _generate_search_terms(spec)
    if not search_terms:
        print("  Geen zoektermen kunnen afleiden.")
        return None
    print(f"  Zoektermen: {search_terms}")

    candidates = []
    seen_ids = set()
    for term in search_terms:
        for d in _search_with_fallback(term, limit=max_candidates):
            if d.id not in seen_ids:
                seen_ids.add(d.id)
                candidates.append(d)
    candidates.sort(key=lambda d: d.downloads or 0, reverse=True)

    for candidate in candidates[:max_candidates]:
        print(f"  Kandidaat: {candidate.id} ({candidate.downloads or 0} downloads)")

        try:
            description = (hf_api.dataset_info(candidate.id).description or "").strip()[:1500] or None
        except Exception:
            description = None

        if not _is_relevant_dataset(spec, candidate.id, description):
            print("    Niet inhoudelijk relevant volgens beschrijving, volgende kandidaat...")
            continue

        filename = _find_data_file(candidate.id)
        if not filename:
            print("    Geen bruikbaar databestand gevonden in deze repo, volgende kandidaat...")
            continue

        url = f"https://huggingface.co/datasets/{candidate.id}/resolve/main/{filename}"
        print(f"    Kandidaat-bestand: {filename}")
        if _verify_url(url):
            print("    Geverifieerd: relevant, bestand bestaat en is ophaalbaar.")
            return {"dataset_id": candidate.id, "filename": filename, "url": url}
        print("    Kon URL niet verifiëren, volgende kandidaat...")

    print("  Geen geverifieerd databestand gevonden onder de kandidaten.")
    return None
