import sys
import os
import json

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from compare_models import (
    compare_experiment_design,
    compare_literature_extraction,
    compare_grading_regression,
    compare_hypothesis_quality,
    compare_chapter_writing_quality,
    compare_relevance_check,
    save_comparison,
)

TOPIC = "hash table collision resolution strategies"
HYPOTHESIS = ("Robin Hood hashing with linear probing maintains a constant average search "
              "cost and bounded variance even at high load factors, outperforming standard "
              "linear probing.")


def load_papers():
    import json
    path = "outputs/literature/papers/hash_table_collision_resolution_strategies/Cuckoo_Hashing_Approaches_20260831_175946.json"
    with open(path, encoding="utf-8") as f:
        papers = json.load(f)
    return [p for p in papers if p.get("relevant")]


# (naam, functie, kwargs) -- ELK draait apart en apart opgeslagen zodat een
# fout in de ene de andere niet blokkeert; SEQUENTIEEL (niet parallel) omdat
# Kimi op dit account maar 1 gelijktijdig verzoek toelaat.
STEPS = [
    ("experiment_design", lambda: compare_experiment_design(TOPIC, HYPOTHESIS, repeats=3)),
    ("literature_extraction", lambda: compare_literature_extraction(
        "Cuckoo Hashing with Pages",
        "Cuckoo hashing places each key in one of two candidate buckets determined by "
        "two hash functions; on collision, an existing key is displaced to its alternate "
        "bucket, recursively, until a vacancy is found or a maximum displacement count is "
        "reached, in which case the table is rehashed with new hash functions.",
    )),
    ("grading_regression", lambda: compare_grading_regression()),
    ("hypothesis_quality", lambda: compare_hypothesis_quality(TOPIC)),
    ("chapter_writing_quality", lambda: compare_chapter_writing_quality(
        TOPIC, "Cuckoo Hashing Approaches", load_papers())),
    ("relevance_check", lambda: compare_relevance_check(repeats_per_item=1)),
]


def main():
    summary = []
    for name, fn in STEPS:
        print(f"\n=== {name} ===")
        try:
            result = fn()
            path = save_comparison(result)
            summary.append({"comparison": name, "status": "ok", "file": path})
        except Exception as e:
            print(f"  MISLUKT: {type(e).__name__}: {e}")
            summary.append({"comparison": name, "status": "failed", "error": str(e)})

    print("\n\n=== SAMENVATTING ===")
    for s in summary:
        print(f"  {s['comparison']}: {s['status']}" + (f" -> {s['file']}" if s.get("file") else f" ({s.get('error')})"))

    with open("evaluation/model_comparison/output/run_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
