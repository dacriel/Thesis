import os
import json
import time
import glob
from datetime import datetime

from datasets import load_dataset, get_dataset_config_names
from transformers import pipeline

from discover_dataset import client, call_with_retry, MODEL

NUM_SAMPLES = 50   # zelfde default als de handmatige baseline in run_experiment.py
THRESHOLD = 0.5    # enkel gebruikt als het model een single-score (regressie-achtige) output geeft


# ---------------------------------------------------------
# STAP 0: Laatste model-discovery-resultaat inladen
# ---------------------------------------------------------

def find_latest_model_discovery(folder: str = "experiment/model_discovery_output") -> str:
    files = glob.glob(os.path.join(folder, "*.json"))
    if not files:
        raise FileNotFoundError(
            f"Geen model-discovery resultaten gevonden in '{folder}'. Draai eerst discover_model.py."
        )
    return max(files, key=os.path.getmtime)


def load_model_discovery(filepath: str) -> dict:
    with open(filepath, encoding="utf-8") as f:
        data = json.load(f)

    if not data.get("chosen_model"):
        raise ValueError(
            f"'{filepath}' bevat geen gekozen model (chosen_model is leeg). "
            f"Draai discover_model.py opnieuw met een geschiktere shortlist."
        )
    return data


def resolve_config_name(dataset_id: str, dataset_context: dict) -> str | None:
    """used_config zit niet altijd al in het model-discovery-bestand — indien nodig
    herleiden we het (goedkoop: enkel de configlijst, geen data)."""
    config_name = dataset_context.get("used_config")
    if config_name:
        return config_name
    try:
        configs = get_dataset_config_names(dataset_id)
        return configs[0] if configs else None
    except Exception:
        return None


# ---------------------------------------------------------
# STAP 1: Een paar echte voorbeeldrijen ophalen (nodig om de veldmapping en
# label-afstemming grounded te kunnen bepalen — geen aannames over veldnamen)
# ---------------------------------------------------------

def load_example_rows(dataset_id: str, config_name: str | None, n: int = 3) -> tuple[list[dict], str]:
    dataset_dict = load_dataset(dataset_id, config_name) if config_name else load_dataset(dataset_id)
    split_name = next(iter(dataset_dict.keys()))
    split = dataset_dict[split_name]
    examples = [dict(row) for row in split.select(range(min(n, len(split))))]
    return examples, split_name


# ---------------------------------------------------------
# STAP 2: Experiment-configuratie afleiden — welke velden zijn text/text_pair,
# en welke modellabel/dataset-labelwaarde betekenen "hallucinatie"?
# ---------------------------------------------------------

CONFIG_SYSTEM_PROMPT = """Je bent een onderzoeksassistent die een concreet, uitvoerbaar
experimentplan opstelt om een gekozen classificatiemodel te evalueren op een gekozen
dataset rond hallucinatiedetectie (of een verwant onderwerp).

Je krijgt: het onderzoeksonderwerp, de dataset (beschrijving, input-/labelvelden, en
een paar ECHTE voorbeeldrijen), en het gekozen model (labelstructuur id2label, en een
beschrijving van hoe het bedacht was te gebruiken).

Bepaal:
1. "text_field" en "text_pair_field": welke van de dataset input-velden aan het model
   gegeven worden als tekstpaar (het model verwacht {"text": ..., "text_pair": ...}).
   Kies UITSLUITEND uit de gegeven input-velden. Als het model maar 1 tekst nodig
   heeft, mag text_pair_field null zijn.
   BELANGRIJK: modellen voor hallucinatiedetectie zijn typisch NLI-achtige
   (entailment) classifiers die een BEWIJS/BRON/CONTEXT-veld (de "premise") toetsen
   tegen de GEGENEREERDE RESPONS/CLAIM (de "hypothesis") — dus "text_field" moet het
   veld zijn dat het brongegeven/bewijsmateriaal bevat waarmee de respons geverifieerd
   kan worden, en "text_pair_field" de eigenlijke respons die beoordeeld wordt. Een
   veld dat enkel de oorspronkelijke VRAAG bevat (zonder bewijsmateriaal) is normaal
   GEEN goede keuze voor text_field, want daarmee kan een respons niet geverifieerd
   worden — er is dan geen brongegeven om tegen te toetsen. Kijk naar de echte
   voorbeeldrijen om te zien welk veld daadwerkelijk feitelijke/inhoudelijke
   brongegevens bevat.
2. "hallucination_label_key": de KEY (zoals in id2label) wiens WAARDE een
   HALLUCINATIE/ONJUISTE respons aanduidt (dus niet 'correct'/'supported'/'factual'
   e.d.). Als id2label niet betekenisvol is (bv. enkel 'LABEL_0'), zet dit op null.
3. "dataset_hallucination_value": de waarde die het dataset-labelveld aanneemt bij een
   HALLUCINATIE/ONJUISTE respons. Baseer dit UITSLUITEND op wat je in de gegeven
   voorbeeldrijen ziet, niet op aannames over de veldnaam.

BELANGRIJKE REGELS:
- Baseer je antwoord uitsluitend op de gegeven informatie. Verzin niets.
- Als iets niet met zekerheid af te leiden is uit de gegeven voorbeelden/beschrijving,
  kies dan de meest waarschijnlijke optie maar leg je onzekerheid uit in "opmerkingen".

Antwoord UITSLUITEND met geldige JSON in dit exacte formaat, zonder extra tekst of
markdown-codeblok:
{
  "text_field": "...",
  "text_pair_field": "..." of null,
  "hallucination_label_key": "..." of null,
  "dataset_hallucination_value": "...",
  "opmerkingen": "..."
}
"""


def determine_experiment_config(topic: str, dataset_context: dict, model_context: dict,
                                 example_rows: list[dict], model: str = MODEL,
                                 max_retries: int = 2) -> dict:
    user_prompt = f"""Onderzoeksonderwerp: {topic}

Dataset: {dataset_context['dataset_id']}
Dataset-beschrijving: {dataset_context.get('description') or '(geen beschrijving)'}
Input-velden: {dataset_context['input_velden']}
Label-velden: {dataset_context['label_velden']}
Voorbeeldrijen (echte data uit de dataset):
{json.dumps(example_rows, ensure_ascii=False, indent=2)}

Model: {model_context['model_id']}
id2label: {model_context.get('id2label')}
Voorgesteld gebruik (uit model-discovery): {model_context.get('gebruik') or '(geen)'}"""

    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                max_tokens=400,
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": CONFIG_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
            )
            parsed = json.loads(response.choices[0].message.content)

            if parsed.get("text_field") not in dataset_context["input_velden"]:
                raise ValueError(f"text_field {parsed.get('text_field')!r} zit niet in input_velden")
            if parsed.get("text_pair_field") not in (None, *dataset_context["input_velden"]):
                raise ValueError(f"text_pair_field {parsed.get('text_pair_field')!r} zit niet in input_velden")

            return parsed
        except Exception as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"Configuratie afleiden poging {attempt + 1} mislukt ({e}), probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                raise RuntimeError(f"Kon geen geldige experiment-configuratie afleiden na {max_retries + 1} pogingen: {e}")


# ---------------------------------------------------------
# STAP 3: Het model laden en het experiment draaien
# ---------------------------------------------------------

def predict_is_hallucination(classifier, text: str, text_pair: str | None,
                              id2label: dict, hallucination_label_key: str | None) -> tuple[bool, dict]:
    inputs = {"text": text} if text_pair is None else {"text": text, "text_pair": text_pair}
    # truncation=True: sommige bronvelden (bv. financiële tabellen als context) zijn
    # langer dan de max. inputlengte van het model — zonder truncatie crasht dat
    # i.p.v. gewoon af te kappen.
    prediction = classifier(inputs, truncation=True)

    if hallucination_label_key is not None and id2label:
        # Echte classificatie: vergelijk de voorspelde labelstring met de string die
        # bij hallucination_label_key hoort (transformers geeft standaard al de
        # id2label-string terug i.p.v. de ruwe index).
        hallucination_label_str = id2label.get(str(hallucination_label_key), id2label.get(hallucination_label_key))
        predicted = (prediction["label"] == hallucination_label_str)
    else:
        # Geen betekenisvolle labelstructuur (bv. enkel 'LABEL_0'): val terug op een
        # score + drempelwaarde, zelfde conventie als de handmatige baseline in
        # run_experiment.py (score < THRESHOLD => hallucinatie).
        predicted = prediction["score"] < THRESHOLD

    return predicted, prediction


def run_experiment(dataset_id: str, config_name: str | None, split_name: str,
                    model_id: str, id2label: dict, exp_config: dict,
                    label_field: str, num_samples: int = NUM_SAMPLES) -> tuple[dict, list[dict]]:
    print(f"Model laden: {model_id}")
    classifier = pipeline("text-classification", model=model_id)

    print(f"Dataset laden: {dataset_id} ({config_name or 'default config'}), split '{split_name}'")
    dataset_dict = load_dataset(dataset_id, config_name) if config_name else load_dataset(dataset_id)
    split = dataset_dict[split_name]
    data = split.select(range(min(num_samples, len(split))))

    text_field = exp_config["text_field"]
    text_pair_field = exp_config.get("text_pair_field")
    hallucination_label_key = exp_config.get("hallucination_label_key")
    dataset_hallucination_value = exp_config["dataset_hallucination_value"]

    results = []
    correct = 0

    for i, example in enumerate(data):
        text = example[text_field]
        text_pair = example[text_pair_field] if text_pair_field else None

        predicted_hallucination, prediction = predict_is_hallucination(
            classifier, text, text_pair, id2label, hallucination_label_key
        )

        ground_truth_value = example[label_field]
        actual_hallucination = (str(ground_truth_value) == str(dataset_hallucination_value))
        is_correct = (predicted_hallucination == actual_hallucination)
        correct += int(is_correct)

        results.append({
            "index": i,
            text_field: text,
            **({text_pair_field: text_pair} if text_pair_field else {}),
            label_field: ground_truth_value,
            "model_prediction": prediction,
            "predicted_hallucination": predicted_hallucination,
            "actual_hallucination": actual_hallucination,
            "correct": is_correct,
        })

        if (i + 1) % 10 == 0:
            print(f"  {i + 1}/{len(data)} verwerkt...")

    accuracy = correct / len(data) if len(data) else 0.0

    summary = {
        "dataset": dataset_id,
        "dataset_config": config_name,
        "model": model_id,
        "num_samples": len(data),
        "text_field": text_field,
        "text_pair_field": text_pair_field,
        "label_field": label_field,
        "hallucination_label_key": hallucination_label_key,
        "dataset_hallucination_value": dataset_hallucination_value,
        "correct_predictions": correct,
        "accuracy": accuracy,
        "timestamp": datetime.now().isoformat(),
    }

    return summary, results


def save_experiment(summary: dict, results: list[dict], folder: str = "experiment/execution_output"):
    os.makedirs(folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    summary_path = f"{folder}/summary_{timestamp}.json"
    results_path = f"{folder}/results_{timestamp}.json"

    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
    with open(results_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"\nSamenvatting opgeslagen in: {summary_path}")
    print(f"Volledige resultaten opgeslagen in: {results_path}")


# ---------------------------------------------------------
# Alles samen
# ---------------------------------------------------------

if __name__ == "__main__":
    discovery_file = find_latest_model_discovery()
    print(f"Model-discovery resultaat inladen uit: {discovery_file}")

    discovery_data = load_model_discovery(discovery_file)
    topic = discovery_data["topic"]
    dataset_context = discovery_data["dataset_context"]
    chosen = discovery_data["chosen_model"]

    model_id = chosen["details"]["model_id"]
    id2label = chosen["details"].get("id2label") or {}
    gebruik = chosen["assessment"].get("gebruik", "")

    print(f"Onderwerp: {topic}")
    print(f"Dataset: {dataset_context['dataset_id']}")
    print(f"Model: {model_id}")

    if chosen["details"].get("pipeline_tag") != "text-classification":
        raise NotImplementedError(
            f"Experiment-executie ondersteunt momenteel enkel modellen met "
            f"pipeline_tag 'text-classification'. Dit model heeft "
            f"'{chosen['details'].get('pipeline_tag')}' — nog niet geautomatiseerd."
        )

    config_name = resolve_config_name(dataset_context["dataset_id"], dataset_context)

    print("\nEnkele voorbeeldrijen ophalen om de experiment-configuratie af te leiden...")
    example_rows, split_name = load_example_rows(dataset_context["dataset_id"], config_name, n=3)

    print("Experiment-configuratie afleiden (veldmapping + label-afstemming)...")
    exp_config = determine_experiment_config(
        topic, dataset_context,
        {"model_id": model_id, "id2label": id2label, "gebruik": gebruik},
        example_rows,
    )
    print(f"Configuratie: {exp_config}")
    if exp_config.get("opmerkingen"):
        print(f"Opmerkingen van het model: {exp_config['opmerkingen']}")

    label_field = dataset_context["label_velden"][0]

    summary, results = run_experiment(
        dataset_context["dataset_id"], config_name, split_name,
        model_id, id2label, exp_config, label_field,
        num_samples=NUM_SAMPLES,
    )

    print("\n" + "=" * 50)
    print("EXPERIMENT SAMENVATTING")
    print("=" * 50)
    print(f"Onderwerp: {topic}")
    print(f"Dataset: {summary['dataset']}")
    print(f"Model: {summary['model']}")
    print(f"Aantal voorbeelden: {summary['num_samples']}")
    print(f"Correcte voorspellingen: {summary['correct_predictions']}/{summary['num_samples']}")
    print(f"Accuracy: {summary['accuracy']:.2%}")

    save_experiment(summary, results)
