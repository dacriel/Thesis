import json
import os
from datetime import datetime

from datasets import load_dataset
from transformers import pipeline

MODEL_NAME = "vikash06/Hallucination-model-True-dataset"
THRESHOLD = 0.5
NUM_SAMPLES = 50  # aantal voorbeelden uit de dataset om te testen


def load_data(num_samples: int):
    dataset = load_dataset("pminervini/HaluEval", "qa")
    data = dataset["data"].select(range(num_samples))
    return data


def get_hallucination_score(classifier, premise: str, hypothesis: str) -> float:
    result = classifier({"text": premise, "text_pair": hypothesis})
    return result["score"]


def is_hallucination(score: float, threshold: float = THRESHOLD) -> bool:
    return score < threshold


def run_experiment(num_samples: int = NUM_SAMPLES):
    print(f"Model laden: {MODEL_NAME}")
    classifier = pipeline("text-classification", model=MODEL_NAME)

    print(f"Dataset laden, {num_samples} voorbeelden...")
    data = load_data(num_samples)

    results = []
    correct_predictions = 0
    total_predictions = 0

    for i, example in enumerate(data):
        knowledge = example["knowledge"]
        question = example["question"]
        right_answer = example["right_answer"]
        hallucinated_answer = example["hallucinated_answer"]

        # Test 1: het correcte antwoord -> model zou GEEN hallucinatie moeten zien
        score_correct = get_hallucination_score(classifier, knowledge, right_answer)
        predicted_hallucination_correct = is_hallucination(score_correct)
        correct_case_right = (predicted_hallucination_correct == False)

        # Test 2: het hallucinerende antwoord -> model zou WEL hallucinatie moeten zien
        score_halluc = get_hallucination_score(classifier, knowledge, hallucinated_answer)
        predicted_hallucination_halluc = is_hallucination(score_halluc)
        correct_case_halluc = (predicted_hallucination_halluc == True)

        correct_predictions += int(correct_case_right) + int(correct_case_halluc)
        total_predictions += 2

        results.append({
            "index": i,
            "question": question,
            "knowledge": knowledge,
            "right_answer": right_answer,
            "hallucinated_answer": hallucinated_answer,
            "score_right_answer": score_correct,
            "predicted_hallucination_right_answer": predicted_hallucination_correct,
            "correct_right_answer_prediction": correct_case_right,
            "score_hallucinated_answer": score_halluc,
            "predicted_hallucination_hallucinated_answer": predicted_hallucination_halluc,
            "correct_hallucinated_answer_prediction": correct_case_halluc,
        })

        if (i + 1) % 10 == 0:
            print(f"  {i + 1}/{num_samples} verwerkt...")

    accuracy = correct_predictions / total_predictions

    summary = {
        "model": MODEL_NAME,
        "dataset": "pminervini/HaluEval (qa)",
        "num_samples": num_samples,
        "threshold": THRESHOLD,
        "total_predictions": total_predictions,
        "correct_predictions": correct_predictions,
        "accuracy": accuracy,
        "timestamp": datetime.now().isoformat(),
    }

    return summary, results


def save_experiment(summary: dict, results: list, folder: str = "experiment/output"):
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


if __name__ == "__main__":
    summary, results = run_experiment(num_samples=NUM_SAMPLES)

    print("\n" + "=" * 50)
    print("EXPERIMENT SAMENVATTING")
    print("=" * 50)
    print(f"Model: {summary['model']}")
    print(f"Dataset: {summary['dataset']}")
    print(f"Aantal voorbeelden: {summary['num_samples']}")
    print(f"Threshold: {summary['threshold']}")
    print(f"Correcte voorspellingen: {summary['correct_predictions']}/{summary['total_predictions']}")
    print(f"Accuracy: {summary['accuracy']:.2%}")

    save_experiment(summary, results)