import os
import json
import time
import glob
from datetime import datetime

from huggingface_hub import ModelCard
from transformers import AutoConfig

from discover_dataset import client, hf_api, call_with_retry, MODEL

# Config
SHORTLIST_SIZE = 8
RESULTS_PER_SEARCH_TERM = 10


# ---------------------------------------------------------
# STAP 0: Laatste dataset-discovery-resultaat inladen
# ---------------------------------------------------------
# Model-discovery bouwt voort op wat discover_dataset.py al gekozen heeft: het
# model moet niet enkel bij het ONDERWERP passen, maar specifiek bij de
# input-/labelvelden van de al gekozen dataset — anders is er geen zinvol
# experiment mee te draaien.

def find_latest_dataset_discovery(folder: str = "experiment/discovery_output") -> str:
    files = glob.glob(os.path.join(folder, "*.json"))
    if not files:
        raise FileNotFoundError(
            f"Geen dataset-discovery resultaten gevonden in '{folder}'. "
            f"Draai eerst discover_dataset.py."
        )
    return max(files, key=os.path.getmtime)


def load_dataset_discovery(filepath: str) -> dict:
    with open(filepath, encoding="utf-8") as f:
        data = json.load(f)

    if not data.get("chosen_dataset"):
        raise ValueError(
            f"'{filepath}' bevat geen gekozen dataset (chosen_dataset is leeg). "
            f"Draai discover_dataset.py opnieuw met een geschiktere shortlist/onderwerp."
        )
    return data


def build_dataset_context(discovery_data: dict) -> dict:
    chosen = discovery_data["chosen_dataset"]
    return {
        "dataset_id": chosen["details"]["dataset_id"],
        "description": chosen["details"].get("description"),
        "input_velden": chosen["assessment"].get("input_velden", []),
        "label_velden": chosen["assessment"].get("label_velden", []),
    }


# ---------------------------------------------------------
# STAP 1: Zoektermen laten voorstellen + modellen zoeken
# ---------------------------------------------------------

MODEL_SEARCH_TERMS_SYSTEM_PROMPT = """Je bent een onderzoeksassistent die helpt bij het
vinden van geschikte, bestaande modellen op Hugging Face voor een experiment.

Je krijgt een onderzoeksonderwerp EN de dataset die al gekozen is om het experiment op
uit te voeren (met beschrijving en input-/labelvelden). Stel 2 tot 3 korte zoektermen
voor om te zoeken in de Hugging Face model-catalogus. Dezelfde beperking als bij
dataset-zoeken geldt hier: de zoekfunctie vereist dat ALLE woorden van de term
overeenkomen met de model-naam, dus:
- Zeer kort: bij voorkeur 1-2 woorden, MAXIMAAL 2.
- In de stijl van typische (vaak hyphenated) Hugging Face model-namen, bv.
  "hallucination-detector", "nli-classifier", "faithfulness".
- Houd rekening met het soort taak dat de dataset-velden suggereren (bv. classificatie
  vs. tekstgeneratie) — niet enkel het onderwerp letterlijk herhalen.

Antwoord UITSLUITEND met geldige JSON, zonder extra tekst of markdown-codeblok:
{"search_terms": ["...", "...", "..."]}
"""


def generate_model_search_terms(topic: str, dataset_context: dict, model: str = MODEL,
                                 max_retries: int = 2) -> list[str]:
    user_prompt = f"""Onderzoeksonderwerp: {topic}

Gekozen dataset: {dataset_context['dataset_id']}
Dataset-beschrijving: {dataset_context.get('description') or '(geen beschrijving)'}
Input-velden: {dataset_context['input_velden']}
Label-velden: {dataset_context['label_velden']}"""

    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                max_tokens=200,
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": MODEL_SEARCH_TERMS_SYSTEM_PROMPT},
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


def search_with_fallback(term: str, limit: int) -> list:
    """Zelfde query-verbredende fallback als in discover_dataset.py: bij 0
    resultaten het laatste woord van de term laten vallen tot er wel resultaten
    zijn of er nog maar 1 woord overblijft."""
    words = term.split()

    while words:
        current = " ".join(words)
        try:
            results = list(call_with_retry(hf_api.list_models, search=current,
                                            sort="downloads", limit=limit))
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


def search_models(search_terms: list[str], limit_per_term: int = RESULTS_PER_SEARCH_TERM) -> list:
    seen_ids = set()
    candidates = []

    for term in search_terms:
        print(f"  Zoeken op Hugging Face met term: '{term}'")
        results = search_with_fallback(term, limit_per_term)
        if not results:
            print(f"  Geen resultaten voor '{term}', zelfs niet na het verbreden van de query.")

        for m in results:
            if m.id not in seen_ids:
                seen_ids.add(m.id)
                candidates.append(m)

    candidates.sort(key=lambda m: m.downloads or 0, reverse=True)
    return candidates


# ---------------------------------------------------------
# STAP 2: Metadata + labelstructuur per kandidaat ophalen
# ---------------------------------------------------------
# BELANGRIJK: we laden hier NOOIT het volledige model (geen pipeline()/
# from_pretrained() op het model zelf). AutoConfig.from_pretrained() haalt enkel
# het kleine config.json-bestand op (architectuur/labelstructuur), geen gewichten.
# Ook hier bewust geen trust_remote_code — kandidaten met een custom loading-script
# worden overgeslagen i.p.v. hun code uit te voeren.

def get_model_details(model_id: str) -> dict:
    details = {
        "model_id": model_id,
        "downloads": None,
        "likes": None,
        "pipeline_tag": None,
        "library_name": None,
        "tags": [],
        "description": None,
        "id2label": None,
        "architecture": None,
        "detail_error": None,
    }

    try:
        info = call_with_retry(hf_api.model_info, model_id)
        details["downloads"] = info.downloads
        details["likes"] = info.likes
        details["pipeline_tag"] = info.pipeline_tag
        details["library_name"] = info.library_name
        details["tags"] = info.tags or []
    except Exception as e:
        details["detail_error"] = f"Kon model_info niet ophalen: {e}"
        return details

    try:
        card = call_with_retry(ModelCard.load, model_id, max_retries=1)
        card_text = (card.text or "").strip()
        details["description"] = card_text[:3000] if card_text else None
    except Exception:
        details["description"] = None  # veel modellen hebben geen (of een lege) model card

    try:
        config = call_with_retry(AutoConfig.from_pretrained, model_id, max_retries=1)
        id2label = getattr(config, "id2label", None)
        details["id2label"] = dict(id2label) if id2label else None
        details["architecture"] = getattr(config, "architectures", None) or getattr(config, "model_type", None)
    except Exception as e:
        details["detail_error"] = (
            (details["detail_error"] + "; " if details["detail_error"] else "")
            + f"Kon config niet ophalen: {e}"
        )

    return details


# ---------------------------------------------------------
# STAP 3: AI-beoordeling per kandidaat
# ---------------------------------------------------------

MODEL_ASSESSMENT_SYSTEM_PROMPT = """Je bent een onderzoeksassistent die beoordeelt of
een bestaand Hugging Face model geschikt is om een experiment mee uit te voeren op een
AL GEKOZEN dataset, rond een gegeven onderzoeksonderwerp.

Je krijgt: het onderzoeksonderwerp, de gekozen dataset (beschrijving + input-/label-
velden), en voor één kandidaat-model de beschikbare metadata (pipeline_tag, library,
tags, downloads, beschrijving/model card indien aanwezig, en de labelstructuur
(id2label) indien die opgehaald kon worden).

BELANGRIJKE REGELS:
- Baseer je oordeel UITSLUITEND op de gegeven informatie. Verzin GEEN informatie over
  het model die niet expliciet vermeld wordt.
- Als de beschrijving ontbreekt of de configuratie niet opgehaald kon worden, zeg dat
  dan expliciet ("niet te bepalen op basis van beschikbare info") in plaats van te
  gokken op basis van enkel de model-naam.
- Beoordeel SPECIFIEK of de input/output-vorm van het model (pipeline_tag,
  id2label/aantal labels) compatibel is met de input-/labelvelden van de gekozen
  dataset. Een model dat enkel qua NAAM relevant klinkt, maar een niet-passende
  taakvorm heeft (bv. tekstgeneratie i.p.v. classificatie, of een labelstructuur die
  niet aansluit bij het label-veld van de dataset), is NIET geschikt.

Antwoord UITSLUITEND met geldige JSON in dit exacte formaat, zonder extra tekst of
markdown-codeblok:
{
  "geschikt": "ja",
  "motivatie": "<korte motivatie, gebaseerd op de gegeven info>",
  "gebruik": "<concrete beschrijving van hoe dit model gebruikt zou worden met de dataset-velden: welke velden als input dienen en hoe de output geïnterpreteerd moet worden>"
}

"geschikt" moet exact "ja", "nee" of "twijfelachtig" zijn. Als "geschikt" niet "ja" is,
mag "gebruik" een lege string zijn.
"""


def assess_model(topic: str, dataset_context: dict, details: dict, model: str = MODEL,
                  max_retries: int = 2) -> dict:
    user_prompt = f"""Onderzoeksonderwerp: {topic}

Gekozen dataset: {dataset_context['dataset_id']}
Dataset-beschrijving: {dataset_context.get('description') or '(geen beschrijving)'}
Input-velden dataset: {dataset_context['input_velden']}
Label-velden dataset: {dataset_context['label_velden']}

Kandidaat-model: {details['model_id']}
Downloads: {details.get('downloads')}
Pipeline tag: {details.get('pipeline_tag')}
Library: {details.get('library_name')}
Tags: {details.get('tags')}
Architectuur: {details.get('architecture')}
id2label: {details.get('id2label')}
{f"(Let op: {details['detail_error']})" if details.get('detail_error') else ""}

Model card / beschrijving:
{details.get('description') or '(geen beschrijving beschikbaar)'}"""

    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                max_tokens=400,
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": MODEL_ASSESSMENT_SYSTEM_PROMPT},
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
                print(f"    Kon model niet beoordelen na {max_retries + 1} pogingen: {e}")
                return {
                    "geschikt": "twijfelachtig",
                    "motivatie": f"Beoordeling mislukt door een API-fout: {e}",
                    "gebruik": "",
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
        return None
    return best


def save_model_discovery(topic: str, dataset_context: dict, candidates: list[dict],
                          chosen: dict | None, folder: str = "experiment/model_discovery_output") -> str:
    os.makedirs(folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = topic.replace(" ", "_").replace("/", "_")
    filename = f"{folder}/{safe_topic}_{timestamp}.json"

    output = {
        "topic": topic,
        "dataset_context": dataset_context,
        "generated_at": datetime.now().isoformat(),
        "candidates": candidates,
        "chosen_model": chosen,
    }

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    print(f"\nModel-discovery-resultaat opgeslagen in: {filename}")
    return filename


# ---------------------------------------------------------
# Alles samen
# ---------------------------------------------------------

def discover_model(topic: str, dataset_context: dict, shortlist_size: int = SHORTLIST_SIZE,
                    model: str = MODEL) -> dict:
    print(f"Zoektermen genereren voor onderwerp: {topic}")
    search_terms = generate_model_search_terms(topic, dataset_context, model=model)
    print(f"Voorgestelde zoektermen: {search_terms}")

    all_terms = [topic] + search_terms
    print("\nModellen zoeken op Hugging Face...")
    found = search_models(all_terms)
    print(f"{len(found)} unieke kandidaten gevonden na deduplicatie.")

    shortlist = found[:shortlist_size]
    print(f"Shortlist van {len(shortlist)} kandidaten (gesorteerd op downloads):")
    for m in shortlist:
        print(f"  - {m.id} ({m.downloads or 0} downloads)")

    candidates = []
    for i, m in enumerate(shortlist, start=1):
        print(f"\n[{i}/{len(shortlist)}] Metadata ophalen voor: {m.id}")
        details = get_model_details(m.id)

        print("    Beoordelen...")
        assessment = assess_model(topic, dataset_context, details, model=model)
        print(f"    -> geschikt: {assessment['geschikt']}")

        candidates.append({"details": details, "assessment": assessment})

    chosen = select_best_candidate(candidates)
    filename = save_model_discovery(topic, dataset_context, candidates, chosen)

    print("\n" + "=" * 80)
    if chosen:
        print(f"GEKOZEN MODEL: {chosen['details']['model_id']}")
        print(f"Motivatie: {chosen['assessment']['motivatie']}")
        print(f"Gebruik: {chosen['assessment']['gebruik']}")
    else:
        print("Geen geschikt model gevonden onder de kandidaten — overweeg de")
        print("shortlist te vergroten of de zoektermen bij te sturen.")

    return {"topic": topic, "candidates": candidates, "chosen_model": chosen, "output_file": filename}


if __name__ == "__main__":
    discovery_file = find_latest_dataset_discovery()
    print(f"Dataset-discovery resultaat inladen uit: {discovery_file}")

    discovery_data = load_dataset_discovery(discovery_file)
    topic = discovery_data["topic"]
    dataset_context = build_dataset_context(discovery_data)

    print(f"Onderwerp: {topic}")
    print(f"Gekozen dataset: {dataset_context['dataset_id']}")
    print(f"Input-velden: {dataset_context['input_velden']}")
    print(f"Label-velden: {dataset_context['label_velden']}\n")

    discover_model(topic, dataset_context)
