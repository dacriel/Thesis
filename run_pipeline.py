import os
import sys
import json
import time
from pathlib import Path
from datetime import datetime

# ---------------------------------------------------------
# Orchestrator: topic -> literatuurstudie + experiment -> thesishoofdstukken,
# in één commando, vanuit de Thesis-rootmap:
#
#   python run_pipeline.py "graph coloring algorithm optimization"
#
# Tot nu toe bestonden alle bouwstenen (formulate_hypothesis, design_experiment,
# run_experiment_with_retries, interpret_results, de literatuurstudie-pipeline,
# write_thesis_chapters), maar werden ze enkel via tijdelijke, niet-opgeslagen
# scripts na elkaar aangeroepen. Dit bestand is dat script, permanent gemaakt.
#
# Belangrijkste ontwerpvraag: wat als een stap onderweg faalt? Aanpak:
# - De literatuurstudie is NOOIT een harde vereiste — als ze faalt of geen
#   bruikbare papers oplevert, gaat het experiment gewoon door (formulate_
#   hypothesis() valt dan vanzelf terug op algemene domeinkennis, zoals het
#   al deed vóór er iets over deze orchestrator bestond).
# - Het experiment-ONTWERP (hypothese + methodologie + validatie) is wel een
#   harde vereiste: zonder goedgekeurde specificatie is er niets om uit te
#   voeren, en stopt de pipeline daar bewust, met een duidelijke eindstatus.
# - Een MISLUKT experiment (na alle hersteltogingen) is GEEN reden om te
#   stoppen: interpret_results() is expliciet ontworpen om ook een mislukt
#   experiment eerlijk te bespreken, en write_thesis_chapters() kan daar dus
#   nog steeds volwaardige hoofdstukken over schrijven.
# ---------------------------------------------------------

THESIS_ROOT = Path(__file__).resolve().parent
for _sub in ["pipeline", "research_design", "sandbox", "execution", "interpretation", "thesis_writing"]:
    sys.path.insert(0, str(THESIS_ROOT / _sub))

# Zie interpretation/interpret_results.py voor waarom dit nodig is: de Windows-
# console-encoding kan anders crashen op bepaalde Unicode-tekens in AI-tekst.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from generate_outline import generate_outline, save_outline                          # noqa: E402
from run_chapter_pipeline import run_pipeline_for_outline                            # noqa: E402
from generate_chapter import load_chapter_data, build_paper_registry, write_full_chapter  # noqa: E402
from literature_chapter import format_references, save_chapter                       # noqa: E402
from design_experiment import design_and_validate_experiment                         # noqa: E402
from execute_experiment import run_experiment_with_retries, save_execution_report    # noqa: E402
from interpret_results import interpret_results, save_interpretation                 # noqa: E402
from write_thesis_chapters import write_thesis_chapters, save_thesis_chapters        # noqa: E402


# ---------------------------------------------------------
# Kleine helper: elke stage uniform timen + falen opvangen + loggen, zonder de
# rest van de pipeline mee te laten crashen
# ---------------------------------------------------------

def _stage(report: dict, name: str, fn, *args, **kwargs):
    print(f"\n{'=' * 80}\nSTAGE: {name}\n{'=' * 80}")
    start = time.time()
    try:
        result = fn(*args, **kwargs)
        duration = round(time.time() - start, 2)
        report["stages"][name] = {"status": "ok", "duration_seconds": duration}
        print(f"-> OK ({duration}s)")
        return result
    except Exception as e:
        duration = round(time.time() - start, 2)
        report["stages"][name] = {"status": "mislukt", "duration_seconds": duration, "error": str(e)}
        print(f"-> MISLUKT na {duration}s: {e}")
        return None


def _write_and_save_literature_chapter(outline: dict) -> str:
    """Bundelt STAP 3+4 van generate_chapter.py + het opslaan, als één stage."""
    chapter_data = load_chapter_data(outline)
    registry = build_paper_registry(chapter_data)
    if not registry:
        raise RuntimeError("Geen bruikbare papers gevonden voor dit onderwerp.")

    chapter_text = write_full_chapter(outline, chapter_data, registry)
    unique_papers = [entry["paper"] for entry in registry.values()]
    references = format_references(unique_papers)
    full_chapter = f"{chapter_text}\n\n{references}\n"
    return save_chapter(outline["main_topic"], full_chapter, folder="data/chapters")


# ---------------------------------------------------------
# De volledige pipeline
# ---------------------------------------------------------

def run_full_pipeline(topic: str, max_results: int = 4, category: str | None = None,
                       max_revision_rounds: int = 2, max_attempts: int = 4,
                       timeout: int = 60, allow_network: bool = True) -> dict:
    pipeline_start = time.time()
    report = {
        "topic": topic,
        "started_at": datetime.now().isoformat(),
        "stages": {},
    }

    print(f"\n{'#' * 80}\nVOLLEDIGE PIPELINE STARTEN VOOR: {topic}\n{'#' * 80}")

    # --- Deel 1: literatuurstudie (nooit blokkerend voor het experiment) ---
    outline = _stage(report, "literature_outline", generate_outline, topic)
    if outline is not None:
        outline_path = save_outline(outline)
        report["stages"]["literature_outline"]["path"] = outline_path
        report["stages"]["literature_outline"]["num_subsections"] = len(outline["subsections"])

        _stage(report, "literature_papers", run_pipeline_for_outline, outline,
               max_results=max_results, category=category)

        chapter_path = _stage(report, "literature_chapter", _write_and_save_literature_chapter, outline)
        if chapter_path:
            report["stages"]["literature_chapter"]["path"] = chapter_path
    else:
        print("\nLiteratuurstudie overgeslagen wegens mislukte outline — het experiment "
              "kan hier zonder literatuurgrond verder (zie formulate_hypothesis.py).")

    # --- Deel 2: experiment-ontwerp (WEL blokkerend: zonder spec kan er niets uitgevoerd worden) ---
    design_result = _stage(report, "experiment_design", design_and_validate_experiment,
                            topic, max_revision_rounds=max_revision_rounds)

    if design_result is None:
        return _finish(report, pipeline_start,
                        note="Geen experiment-specificatie kunnen genereren — pipeline stopt hier.")

    report["stages"]["experiment_design"]["rounds_needed"] = design_result["rounds_needed"]
    report["stages"]["experiment_design"]["fully_approved"] = design_result["fully_approved"]
    report["stages"]["experiment_design"]["hypothesis"] = design_result["hypothesis"]["hypothesis"]
    spec = design_result["final_spec"]

    if not design_result["fully_approved"]:
        print("\nWAARSCHUWING: specificatie niet volledig goedgekeurd door de validatiestap, "
              "wordt toch uitgevoerd — zie 'final_validation' in research_design/output/.")

    # --- Deel 3: uitvoering (een MISLUKT experiment is geen reden om te stoppen) ---
    exec_report = _stage(report, "experiment_execution", run_experiment_with_retries, spec,
                          max_attempts=max_attempts, timeout=timeout, allow_network=allow_network)

    if exec_report is not None:
        exec_path = save_execution_report(exec_report)
        report["stages"]["experiment_execution"]["path"] = exec_path
        report["stages"]["experiment_execution"]["experiment_succeeded"] = exec_report["success"]
        report["stages"]["experiment_execution"]["attempts_made"] = exec_report["attempts_made"]

    # --- Deel 4: interpretatie ---
    interpretation = None
    if exec_report is not None:
        interpretation = _stage(report, "experiment_interpretation", interpret_results, exec_report)
        if interpretation is not None:
            interp_path = save_interpretation(topic, exec_report, interpretation)
            report["stages"]["experiment_interpretation"]["path"] = interp_path
            report["stages"]["experiment_interpretation"]["hypothesis_verdict"] = \
                interpretation["hypothesis_verdict"]["verdict"]
    else:
        print("\nInterpretatie overgeslagen: geen uitvoeringsverslag beschikbaar.")

    # --- Deel 5: synthese naar thesishoofdstukken ---
    if exec_report is not None and interpretation is not None:
        chapters = _stage(report, "thesis_chapters", write_thesis_chapters, topic)
        if chapters is not None:
            md_path, json_path = save_thesis_chapters(chapters)
            report["stages"]["thesis_chapters"]["md_path"] = md_path
            report["stages"]["thesis_chapters"]["json_path"] = json_path
    else:
        print("\nThesishoofdstukken overgeslagen: geen volledig uitvoerings- en "
              "interpretatieverslag beschikbaar om op te baseren.")
        report["stages"]["thesis_chapters"] = {
            "status": "overgeslagen",
            "reason": "geen uitvoerings-/interpretatieverslag beschikbaar",
        }

    return _finish(report, pipeline_start)


# ---------------------------------------------------------
# Afronding: eindstatus bepalen + opslaan + samenvatting tonen
# ---------------------------------------------------------

def _determine_final_status(report: dict) -> str:
    stages = report["stages"]
    if stages.get("thesis_chapters", {}).get("status") == "ok":
        if stages.get("literature_chapter", {}).get("status") == "ok":
            return "compleet"
        return "compleet_zonder_literatuur"
    if stages.get("experiment_execution", {}).get("status") == "ok":
        return "gedeeltelijk_geen_thesishoofdstukken"
    if stages.get("experiment_design", {}).get("status") == "ok":
        return "gedeeltelijk_geen_uitvoering"
    return "mislukt"


def _finish(report: dict, pipeline_start: float, note: str | None = None) -> dict:
    report["finished_at"] = datetime.now().isoformat()
    report["total_duration_seconds"] = round(time.time() - pipeline_start, 2)
    report["final_status"] = _determine_final_status(report)
    if note:
        report["note"] = note
        print(f"\n{note}")

    path = save_pipeline_report(report)
    report["report_path"] = path
    print_pipeline_summary(report)
    return report


def save_pipeline_report(report: dict, folder: str = "pipeline_runs") -> str:
    os.makedirs(folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = report["topic"].replace(" ", "_").replace("/", "_")
    filename = f"{folder}/{safe_topic}_{timestamp}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    print(f"\nPipeline-verslag opgeslagen in: {filename}")
    return filename


def print_pipeline_summary(report: dict):
    print(f"\n{'#' * 80}\nPIPELINE AFGEROND VOOR: {report['topic']}\n{'#' * 80}")
    print(f"Eindstatus: {report['final_status']}")
    print(f"Totale duur: {report['total_duration_seconds']}s")
    print("\nPer stage:")
    for name, info in report["stages"].items():
        status = info.get("status", "?")
        duration = info.get("duration_seconds")
        extra = f" ({duration}s)" if duration is not None else ""
        print(f"  - {name}: {status}{extra}")
        if info.get("path"):
            print(f"      -> {info['path']}")
        if info.get("md_path"):
            print(f"      -> {info['md_path']}")
        if info.get("error"):
            print(f"      fout: {info['error']}")


# ---------------------------------------------------------
# Alles samen
# ---------------------------------------------------------

if __name__ == "__main__":
    topic = sys.argv[1] if len(sys.argv) > 1 else "graph coloring algorithm optimization"
    run_full_pipeline(topic)
