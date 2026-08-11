import os
import json
import time
from datetime import datetime

from dotenv import load_dotenv
from openai import OpenAI
from huggingface_hub import HfApi
from datasets import load_dataset_builder, get_dataset_config_names

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
hf_api = HfApi()

# Config — makkelijk aan te passen zonder de logica te moeten lezen
SHORTLIST_SIZE = 8              # aantal kandidaat-datasets dat uiteindelijk beoordeeld wordt
RESULTS_PER_SEARCH_TERM = 10    # ruwe resultaten opgehaald per zoekterm, voor dedup + sortering
MODEL = "gpt-4o"


# ---------------------------------------------------------
# Kleine retry-wrapper — zelfde backoff-stijl als get_full_text()
# in literature_study.py (attempt-loop, wait = 5 * (attempt + 1))
# ---------------------------------------------------------

def call_with_retry(fn, *args, max_retries: int = 2, **kwargs):
    for attempt in range(max_retries + 1):
        try:
            return fn(*args, **kwargs)
        except Exception as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"    '{fn.__name__}' mislukt ({e}), probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                raise


# ---------------------------------------------------------
# STAP 1: Zoektermen laten voorstellen + datasets zoeken
# ---------------------------------------------------------

SEARCH_TERMS_SYSTEM_PROMPT = """Je bent een onderzoeksassistent die helpt bij het vinden
van geschikte datasets op Hugging Face voor een experimenteel onderzoek.

Je krijgt een onderzoeksonderwerp. Stel 2 tot 3 korte, concrete zoektermen voor die
gebruikt zullen worden om te zoeken in de Hugging Face dataset-catalogus. Deze
zoekfunctie is een eenvoudige trefwoord-zoekfunctie die vereist dat ALLE woorden van
de zoekterm overeenkomen met de dataset-naam — hoe meer woorden, hoe groter de kans
op 0 resultaten. De termen moeten daarom:
- Zeer kort zijn: bij voorkeur 1-2 woorden, MAXIMAAL 2 woorden. Vermijd volzinnen of
  de letterlijke onderwerptekst.
- In de stijl zijn van typische (vaak hyphenated) Hugging Face dataset-namen, bv.
  "hallucination-detection", "fact-checking", "faithfulness" — dus specifieke
  vakterminologie/kernbegrippen, geen brede omschrijvingen.
- Gerelateerd zijn aan het onderwerp maar niet allemaal identiek — denk aan
  synoniemen of specifieke deelaspecten/taken binnen het onderwerp.

Antwoord UITSLUITEND met geldige JSON, zonder extra tekst of markdown-codeblok:
{"search_terms": ["...", "...", "..."]}
"""


def generate_search_terms(topic: str, model: str = MODEL, max_retries: int = 2) -> list[str]:
    user_prompt = f"Onderzoeksonderwerp: {topic}"

    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                max_tokens=200,
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": SEARCH_TERMS_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
            )
            terms = json.loads(response.choices[0].message.content)["search_terms"]
            if not terms:
                raise ValueError("Leeg antwoord ontvangen")
            return terms
        except Exception as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"Zoektermen genereren poging {attempt + 1} mislukt ({e}), probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                raise RuntimeError(f"Kon geen zoektermen genereren na {max_retries + 1} pogingen: {e}")


def search_with_fallback(term: str, limit_per_term: int) -> list:
    """
    HF's zoekfunctie vereist blijkbaar dat ALLE woorden van de term voorkomen in de
    dataset-naam — bij generieke of lange termen (zoals de letterlijke onderwerptekst)
    levert dat vaak 0 resultaten op, ook al vind je met minder woorden wél iets.
    Zelfde soort probleem als de AND-query bij arXiv in run_chapter_pipeline.py, en
    dezelfde oplossing: bij 0 resultaten het laatste woord laten vallen tot er
    resultaten zijn of er nog maar 1 woord overblijft.
    """
    words = term.split()

    while words:
        current = " ".join(words)
        try:
            results = list(call_with_retry(hf_api.list_datasets, search=current,
                                            sort="downloads", limit=limit_per_term))
        except Exception as e:
            print(f"  Zoekopdracht voor '{current}' mislukt, overgeslagen: {e}")
            return []

        if results:
            if len(words) < len(term.split()):
                print(f"  (Query verbreed: '{term}' gaf 0 resultaten, gebruikt: '{current}')")
            return results

        if len(words) == 1:
            break
        words = words[:-1]

    return []


def search_datasets(search_terms: list[str], limit_per_term: int = RESULTS_PER_SEARCH_TERM) -> list:
    """
    Zoekt op Hugging Face met elke term afzonderlijk (met fallback bij 0 resultaten),
    dedupliceert op dataset-id, en sorteert het geheel zelf op downloads (i.p.v. te
    vertrouwen op de sortering per individuele zoekopdracht) als ruwe, eerste
    kwaliteitsindicator.
    """
    seen_ids = set()
    candidates = []

    for term in search_terms:
        print(f"  Zoeken op Hugging Face met term: '{term}'")
        results = search_with_fallback(term, limit_per_term)
        if not results:
            print(f"  Geen resultaten voor '{term}', zelfs niet na het verbreden van de query.")

        for d in results:
            if d.id not in seen_ids:
                seen_ids.add(d.id)
                candidates.append(d)

    candidates.sort(key=lambda d: d.downloads or 0, reverse=True)
    return candidates


# ---------------------------------------------------------
# STAP 2: Metadata + featurestructuur per kandidaat ophalen
# ---------------------------------------------------------
# BELANGRIJK: we downloaden hier NOOIT de volledige dataset. load_dataset_builder()
# haalt enkel het schema/de metadata op. We laten ook trust_remote_code bewust op
# de standaardwaarde (False/niet meegegeven) staan — dit script doorzoekt willekeurige,
# nog niet gecureerde kandidaten, en het automatisch uitvoeren van externe loading-
# scripts van onbekende datasets is een reëel veiligheidsrisico. Datasets die daardoor
# falen worden gewoon overgeslagen met een duidelijke foutmelding i.p.v. hun code uit
# te voeren.

def _fetch_config_and_features(dataset_id: str):
    configs = get_dataset_config_names(dataset_id)
    first_config = configs[0] if configs else None
    builder = load_dataset_builder(dataset_id, first_config) if first_config else load_dataset_builder(dataset_id)
    features = None
    if builder.info.features:
        features = {name: str(feat) for name, feat in builder.info.features.items()}
    return configs, first_config, features


def get_dataset_details(dataset_id: str) -> dict:
    details = {
        "dataset_id": dataset_id,
        "downloads": None,
        "likes": None,
        "tags": [],
        "description": None,
        "configs": [],
        "used_config": None,
        "features": None,
        "features_error": None,
    }

    try:
        info = call_with_retry(hf_api.dataset_info, dataset_id)
        details["downloads"] = info.downloads
        details["likes"] = info.likes
        details["tags"] = info.tags or []
        details["description"] = (info.description or "").strip()[:3000] or None
    except Exception as e:
        details["features_error"] = f"Kon dataset_info niet ophalen: {e}"
        return details

    try:
        configs, used_config, features = call_with_retry(
            _fetch_config_and_features, dataset_id, max_retries=1
        )
        details["configs"] = configs
        details["used_config"] = used_config
        details["features"] = features
    except Exception as e:
        details["features_error"] = f"Kon features niet ophalen: {e}"

    return details


# ---------------------------------------------------------
# STAP 3: AI-beoordeling per kandidaat
# ---------------------------------------------------------

DATASET_ASSESSMENT_SYSTEM_PROMPT = """Je bent een onderzoeksassistent die beoordeelt of
een Hugging Face dataset geschikt is om een experiment op uit te voeren rond een
gegeven onderzoeksonderwerp.

Je krijgt: het onderzoeksonderwerp, en voor één kandidaat-dataset de beschikbare
metadata (dataset-ID, tags, downloads, beschrijving indien aanwezig, en de
featurestructuur/kolommen indien die opgehaald kon worden).

BELANGRIJKE REGELS:
- Baseer je oordeel UITSLUITEND op de gegeven informatie. Verzin GEEN informatie over
  de dataset die niet expliciet vermeld wordt.
- Als de beschrijving ontbreekt of de features niet opgehaald konden worden, zeg dat
  dan expliciet ("niet te bepalen op basis van beschikbare info") in plaats van te
  gokken op basis van enkel de dataset-naam.
- Wees kritisch: een dataset die qua NAAM gerelateerd klinkt maar waarvan de features
  niet duidelijk bruikbaar zijn voor een experiment rond dit onderwerp, is NIET
  automatisch geschikt.

Antwoord UITSLUITEND met geldige JSON in dit exacte formaat, zonder extra tekst of
markdown-codeblok:
{
  "geschikt": "ja",
  "motivatie": "<korte motivatie, gebaseerd op de gegeven info>",
  "input_velden": ["<veldnaam>", "..."],
  "label_velden": ["<veldnaam>", "..."]
}

"geschikt" moet exact "ja", "nee" of "twijfelachtig" zijn. Als "geschikt" niet "ja" is,
mogen input_velden en label_velden lege lijsten zijn.
"""


def assess_dataset(topic: str, details: dict, model: str = MODEL, max_retries: int = 2) -> dict:
    features_text = (
        json.dumps(details["features"], ensure_ascii=False)
        if details.get("features")
        else f"Niet beschikbaar ({details.get('features_error') or 'onbekende reden'})"
    )

    user_prompt = f"""Onderzoeksonderwerp: {topic}

Kandidaat-dataset: {details['dataset_id']}
Downloads: {details.get('downloads')}
Tags: {details.get('tags')}
Beschikbare configs: {details.get('configs')}
Gebruikte config voor featurestructuur: {details.get('used_config')}
Features: {features_text}

Beschrijving:
{details.get('description') or '(geen beschrijving beschikbaar)'}"""

    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                max_tokens=400,
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": DATASET_ASSESSMENT_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
            )
            parsed = json.loads(response.choices[0].message.content)
            if parsed.get("geschikt") not in ("ja", "nee", "twijfelachtig"):
                raise ValueError(f"Onverwachte 'geschikt'-waarde: {parsed.get('geschikt')!r}")
            return parsed
        except Exception as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"    Beoordeling mislukt ({e}), probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                print(f"    Kon dataset niet beoordelen na {max_retries + 1} pogingen: {e}")
                return {
                    "geschikt": "twijfelachtig",
                    "motivatie": f"Beoordeling mislukt door een API-fout: {e}",
                    "input_velden": [],
                    "label_velden": [],
                }


# ---------------------------------------------------------
# STAP 4: Selectie + opslaan
# ---------------------------------------------------------

_GESCHIKTHEID_RANK = {"ja": 2, "twijfelachtig": 1, "nee": 0}


def select_best_candidate(candidates: list[dict]) -> dict | None:
    if not candidates:
        return None

    ranked = sorted(
        candidates,
        key=lambda c: (
            _GESCHIKTHEID_RANK.get(c["assessment"]["geschikt"], 0),
            c["details"].get("downloads") or 0,
        ),
        reverse=True,
    )

    best = ranked[0]
    if _GESCHIKTHEID_RANK.get(best["assessment"]["geschikt"], 0) == 0:
        return None  # geen enkele kandidaat werd "ja" of "twijfelachtig" bevonden
    return best


def save_discovery(topic: str, candidates: list[dict], chosen: dict | None,
                    folder: str = "experiment/discovery_output") -> str:
    os.makedirs(folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = topic.replace(" ", "_").replace("/", "_")
    filename = f"{folder}/{safe_topic}_{timestamp}.json"

    output = {
        "topic": topic,
        "generated_at": datetime.now().isoformat(),
        "candidates": candidates,
        "chosen_dataset": chosen,
    }

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    print(f"\nDiscovery-resultaat opgeslagen in: {filename}")
    return filename


# ---------------------------------------------------------
# Alles samen
# ---------------------------------------------------------

def discover_dataset(topic: str, shortlist_size: int = SHORTLIST_SIZE, model: str = MODEL) -> dict:
    print(f"Zoektermen genereren voor onderwerp: {topic}")
    search_terms = generate_search_terms(topic, model=model)
    print(f"Voorgestelde zoektermen: {search_terms}")

    all_terms = [topic] + search_terms
    print("\nDatasets zoeken op Hugging Face...")
    found = search_datasets(all_terms)
    print(f"{len(found)} unieke kandidaten gevonden na deduplicatie.")

    shortlist = found[:shortlist_size]
    print(f"Shortlist van {len(shortlist)} kandidaten (gesorteerd op downloads):")
    for d in shortlist:
        print(f"  - {d.id} ({d.downloads or 0} downloads)")

    candidates = []
    for i, d in enumerate(shortlist, start=1):
        print(f"\n[{i}/{len(shortlist)}] Metadata ophalen voor: {d.id}")
        details = get_dataset_details(d.id)

        print("    Beoordelen...")
        assessment = assess_dataset(topic, details, model=model)
        print(f"    -> geschikt: {assessment['geschikt']}")

        candidates.append({"details": details, "assessment": assessment})

    chosen = select_best_candidate(candidates)
    filename = save_discovery(topic, candidates, chosen)

    print("\n" + "=" * 80)
    if chosen:
        print(f"GEKOZEN DATASET: {chosen['details']['dataset_id']}")
        print(f"Motivatie: {chosen['assessment']['motivatie']}")
        print(f"Input-velden: {chosen['assessment']['input_velden']}")
        print(f"Label-velden: {chosen['assessment']['label_velden']}")
    else:
        print("Geen geschikte dataset gevonden onder de kandidaten — overweeg de")
        print("shortlist te vergroten of het onderwerp scherper te formuleren.")

    return {"topic": topic, "candidates": candidates, "chosen_dataset": chosen, "output_file": filename}


if __name__ == "__main__":
    topic = "hallucination detection in large language models"
    discover_dataset(topic)
