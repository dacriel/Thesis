import os
import sys
import json
import subprocess
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from topics import NEW_TOPIC_SAMPLE  # noqa: E402

THESIS_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PYTHON = sys.executable

# ---------------------------------------------------------
# Draait run_pipeline.py voor elk onderwerp in topics.NEW_TOPIC_SAMPLE, na
# elkaar (NIET parallel -- verschillende topics delen dezelfde Docker-
# sandbox/rate limits, en sequentieel maakt het makkelijker om een vastgelopen
# run te herkennen). Elk onderwerp loopt in een APART subprocess zodat een
# crash in de ene run de volgende niet meesleurt.
#
# BEWUST GEEN automatische herhalingen/foutafhandeling voorbij wat
# run_pipeline.py zelf al doet -- dit script observeert enkel, het grijpt
# niet in de pipeline zelf in.


def run_one(topic: str) -> dict:
    print(f"\n{'=' * 80}\nSTART: {topic}\n{'=' * 80}")
    start = datetime.now()
    result = subprocess.run(
        [PYTHON, "run_pipeline.py", topic],
        cwd=THESIS_ROOT,
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    duration = (datetime.now() - start).total_seconds()
    print(result.stdout[-3000:])
    if result.returncode != 0:
        print(f"STDERR (laatste 2000 tekens):\n{result.stderr[-2000:]}")
    return {
        "topic": topic,
        "returncode": result.returncode,
        "wall_clock_seconds": round(duration, 1),
    }


def main():
    log = []
    for topic, subfield in NEW_TOPIC_SAMPLE:
        outcome = run_one(topic)
        outcome["subfield"] = subfield
        log.append(outcome)
        # Tussentijds opslaan -- als run N crasht, is het werk van runs 1..N-1
        # niet verloren.
        os.makedirs("evaluation/pipeline_metrics/output", exist_ok=True)
        with open("evaluation/pipeline_metrics/output/topic_sample_run_log.json", "w", encoding="utf-8") as f:
            json.dump(log, f, indent=2, ensure_ascii=False)

    print("\n\n=== SAMENVATTING ===")
    for entry in log:
        status = "OK" if entry["returncode"] == 0 else f"FOUT (code {entry['returncode']})"
        print(f"  {entry['topic']} [{entry['subfield']}]: {status}, {entry['wall_clock_seconds']}s")


if __name__ == "__main__":
    main()
