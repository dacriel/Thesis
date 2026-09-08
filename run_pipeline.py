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
#
# KWALITEITSLUS (sinds 8 september 2026, promotor-feedback: "loop het, niet
# lineair"): uitvoering + interpretatie draaien samen in een lus die opnieuw
# probeert als het resultaat niet goed genoeg is — met de reden van de vorige
# mislukking als feedback voor de volgende poging (zie execute_experiment.py,
# generate_experiment_code()'s fidelity_feedback-parameter).
#
# BEWUSTE, BELANGRIJKE GRENS aan wat "niet goed genoeg" betekent: dit gaat
# UITSLUITEND over of de uitvoering ECHT deed wat de specificatie beschrijft
# (fidelity_to_specification != "volledig", of een niet-conclusief resultaat).
# Het gaat NOOIT over of de hypothese bevestigd werd. Een VERWORPEN hypothese
# is een geldig, eerlijk wetenschappelijk resultaat — opnieuw loopen tot de
# hypothese wél bevestigd wordt zou neerkomen op resultaten "shoppen"
# (p-hacking), en dat zou net de eerlijkheidsfilosofie ondermijnen die de rest
# van dit project bewaakt (zie interpret_results.py, thesis_writing/...).
# Zie _quality_gate_passed() hieronder voor de exacte, letterlijke grens.
# ---------------------------------------------------------

THESIS_ROOT = Path(__file__).resolve().parent
for _sub in ["pipeline", "research_design", "sandbox", "execution", "interpretation", "thesis_writing", "grading"]:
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
from grade_thesis import grade_thesis, save_grading_report, render_grading_markdown  # noqa: E402
import shutil                                                                        # noqa: E402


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


def _grade_generated_thesis(topic: str, md_path: str) -> dict:
    """Leest het net opgeslagen, samengevoegde thesisdocument terug in en laat
    het beoordelen door grade_thesis() -- puur een dunne wrapper zodat dit als
    één _stage()-aanroep past."""
    with open(md_path, encoding="utf-8") as f:
        thesis_text = f.read()
    return grade_thesis(topic, thesis_text)


def _build_final_package(topic: str, thesis_md_path: str, grading: dict,
                          folder: str = "final_output") -> str:
    """
    Bundelt de twee eindresultaten van een run -- het thesisdocument en het
    beoordelingsrapport -- samen in één map, zodat je niet doorheen 6 losse
    output-mappen (data/, execution/output/, ..., grading/output/) hoeft te
    zoeken om het eindresultaat te vinden. De onderliggende, gedetailleerde
    output van elke stage blijft OOK gewoon op zijn eigen plek staan (dit is
    een kopie/bundel, geen verplaatsing) -- dat blijft het volledige audit-spoor.
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = topic.replace(" ", "_").replace("/", "_")
    package_dir = os.path.join(folder, f"{safe_topic}_{timestamp}")
    os.makedirs(package_dir, exist_ok=True)

    # Thesisdocument + eventuele bijhorende figuur (zelfde bestandsnaam als het
    # origineel, anders breekt de relatieve Markdown-afbeeldingsverwijzing).
    thesis_dir = os.path.dirname(thesis_md_path)
    thesis_basename = os.path.splitext(os.path.basename(thesis_md_path))[0]
    shutil.copyfile(thesis_md_path, os.path.join(package_dir, "thesis.md"))
    thesis_json_path = os.path.join(thesis_dir, f"{thesis_basename}.json")
    if os.path.isfile(thesis_json_path):
        shutil.copyfile(thesis_json_path, os.path.join(package_dir, "thesis_full_data.json"))
    plot_candidate = os.path.join(thesis_dir, f"{thesis_basename}_plot.png")
    if os.path.isfile(plot_candidate):
        # In thesis.md wordt de figuur nog naar de OUDE bestandsnaam verwezen --
        # kopieer dus onder dezelfde naam zodat de afbeelding ook hier zichtbaar blijft.
        shutil.copyfile(plot_candidate, os.path.join(package_dir, os.path.basename(plot_candidate)))

    # Beoordelingsrapport: leesbare Markdown + de volledige JSON.
    grading_md = render_grading_markdown(topic, grading)
    with open(os.path.join(package_dir, "grading_report.md"), "w", encoding="utf-8") as f:
        f.write(grading_md)
    with open(os.path.join(package_dir, "grading_report_full_data.json"), "w", encoding="utf-8") as f:
        json.dump({"topic": topic, "generated_at": datetime.now().isoformat(), "grading": grading},
                   f, indent=2, ensure_ascii=False)

    print(f"\nEindpakket (thesis + beoordeling) samengesteld in: {package_dir}")
    return package_dir


# ---------------------------------------------------------
# Kwaliteitslus rond uitvoering + interpretatie
# ---------------------------------------------------------

def _quality_gate_passed(interpretation: dict) -> bool:
    """
    De ENIGE grens die bepaalt of een resultaat "goed genoeg" is om te
    aanvaarden: was de uitvoering ECHT trouw aan de specificatie, en is er een
    conclusief resultaat? Dit toetst NOOIT of de hypothese bevestigd werd --
    zie de uitleg bovenaan dit bestand.
    """
    fidelity = interpretation["fidelity_to_specification"]["assessment"]
    verdict = interpretation["hypothesis_verdict"]["verdict"]
    return fidelity == "volledig" and verdict != "niet_conclusief"


def _build_fidelity_feedback(interpretation: dict) -> str:
    fidelity = interpretation["fidelity_to_specification"]
    limitations = interpretation.get("limitations") or []
    return (
        f"Een vorige poging voor dit experiment werd door de interpretatie-agent "
        f"beoordeeld als NIET volledig trouw aan de specificatie "
        f"(beoordeling: '{fidelity['assessment']}'): {fidelity['explanation']} "
        + (f"Gerapporteerde beperkingen: {'; '.join(limitations)}. " if limitations else "")
        + "Deze nieuwe poging MOET elke stap uit de specificatie ECHT implementeren "
          "-- vooral het onderdeel dat hierboven als vereenvoudigd/onvolledig "
          "beoordeeld werd. Gebruik geen kortere weg of placeholder enkel om "
          "output.json te kunnen wegschrijven."
    )


def _run_execution_and_interpretation_with_quality_loop(
    report: dict, topic: str, spec: dict, max_attempts: int, timeout: int,
    allow_network: bool, max_quality_rounds: int,
) -> tuple[dict | None, dict | None]:
    """
    Draait uitvoering + interpretatie samen, en herhaalt (met feedback) zolang
    _quality_gate_passed() niet gehaald wordt, tot max_quality_rounds extra
    pogingen. Slaat ELKE ronde gewoon op zoals voorheen (save_execution_report/
    save_interpretation) -- omdat write_thesis_chapters() altijd het NIEUWSTE
    bestand per onderwerp gebruikt, hoeft er verder niets aangepast te worden
    om automatisch de laatste ronde te gebruiken.
    """
    exec_report, interpretation = None, None
    fidelity_feedback, previous_code = None, None
    quality_log = []

    for quality_round in range(max_quality_rounds + 1):
        suffix = "" if quality_round == 0 else f"_kwaliteitsronde{quality_round}"
        exec_name = f"experiment_execution{suffix}"
        interp_name = f"experiment_interpretation{suffix}"

        if quality_round > 0:
            print(f"\n>>> Kwaliteitsronde {quality_round}/{max_quality_rounds}: "
                  f"vorige poging niet goed genoeg, nieuwe poging met feedback...")

        exec_report = _stage(report, exec_name, run_experiment_with_retries, spec,
                              max_attempts=max_attempts, timeout=timeout, allow_network=allow_network,
                              fidelity_feedback=fidelity_feedback, previous_code=previous_code)
        if exec_report is None:
            return None, None

        exec_path = save_execution_report(exec_report)
        report["stages"][exec_name]["path"] = exec_path
        report["stages"][exec_name]["experiment_succeeded"] = exec_report["success"]
        report["stages"][exec_name]["attempts_made"] = exec_report["attempts_made"]

        interpretation = _stage(report, interp_name, interpret_results, exec_report)
        if interpretation is None:
            return exec_report, None

        interp_path = save_interpretation(topic, exec_report, interpretation)
        report["stages"][interp_name]["path"] = interp_path
        report["stages"][interp_name]["hypothesis_verdict"] = interpretation["hypothesis_verdict"]["verdict"]
        report["stages"][interp_name]["fidelity"] = interpretation["fidelity_to_specification"]["assessment"]

        quality_log.append({
            "round": quality_round,
            "fidelity": interpretation["fidelity_to_specification"]["assessment"],
            "hypothesis_verdict": interpretation["hypothesis_verdict"]["verdict"],
        })

        if _quality_gate_passed(interpretation):
            print(f"\nKwaliteitspoort gehaald (ronde {quality_round}): trouw aan specificatie "
                  f"'volledig', hypothese-oordeel conclusief.")
            break

        if quality_round == max_quality_rounds:
            print(f"\nWAARSCHUWING: kwaliteitspoort niet gehaald na {max_quality_rounds + 1} "
                  f"ronde(s) -- de laatste poging wordt toch gebruikt voor de thesishoofdstukken.")
            break

        print(f"\nKwaliteitspoort NIET gehaald (trouw: "
              f"{interpretation['fidelity_to_specification']['assessment']}, hypothese-oordeel: "
              f"{interpretation['hypothesis_verdict']['verdict']}).")
        fidelity_feedback = _build_fidelity_feedback(interpretation)
        successful_attempt = next((a for a in exec_report["attempts_log"] if a["success"]), None)
        previous_code = successful_attempt["code"] if successful_attempt else None

    report["quality_loop"] = quality_log
    report["quality_rounds_needed"] = quality_log[-1]["round"] if quality_log else 0
    return exec_report, interpretation


# ---------------------------------------------------------
# De volledige pipeline
# ---------------------------------------------------------

def run_full_pipeline(topic: str, max_results: int = 4, category: str | None = None,
                       max_revision_rounds: int = 2, max_attempts: int = 4,
                       timeout: int = 60, allow_network: bool = True,
                       max_quality_rounds: int = 2) -> dict:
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

    # --- Deel 3+4: uitvoering + interpretatie, samen in een kwaliteitslus (een
    # MISLUKT experiment na alle pogingen is nog steeds geen reden om te stoppen --
    # zie _run_execution_and_interpretation_with_quality_loop()) ---
    exec_report, interpretation = _run_execution_and_interpretation_with_quality_loop(
        report, topic, spec, max_attempts=max_attempts, timeout=timeout,
        allow_network=allow_network, max_quality_rounds=max_quality_rounds,
    )

    # --- Deel 5: synthese naar thesishoofdstukken ---
    md_path = None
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

    # --- Deel 6: beoordeling — de LAATSTE agent van de architectuur (promotor-
    # feedback 8 september 2026), beoordeelt het gegenereerde document tegen de
    # officiële UGent-rubric (zie grading/rubric.py + grading/grade_thesis.py).
    if md_path is not None:
        grading = _stage(report, "thesis_grading", _grade_generated_thesis, topic, md_path)
        if grading is not None:
            grading_path = save_grading_report(topic, grading)
            report["stages"]["thesis_grading"]["path"] = grading_path

            # --- Deel 7: eindpakket — thesis + beoordeling samengebundeld in één map ---
            package_dir = _stage(report, "final_package", _build_final_package,
                                  topic, md_path, grading)
            if package_dir is not None:
                report["stages"]["final_package"]["path"] = package_dir
    else:
        print("\nBeoordeling overgeslagen: geen gegenereerd thesisdocument beschikbaar.")
        report["stages"]["thesis_grading"] = {
            "status": "overgeslagen",
            "reason": "geen thesisdocument beschikbaar",
        }

    return _finish(report, pipeline_start)


# ---------------------------------------------------------
# Afronding: eindstatus bepalen + opslaan + samenvatting tonen
# ---------------------------------------------------------

def _determine_final_status(report: dict) -> str:
    stages = report["stages"]
    if stages.get("thesis_chapters", {}).get("status") == "ok":
        graded = stages.get("thesis_grading", {}).get("status") == "ok"
        has_literature = stages.get("literature_chapter", {}).get("status") == "ok"
        if graded and has_literature:
            return "compleet"
        if graded:
            return "compleet_zonder_literatuur"
        if has_literature:
            return "compleet_zonder_beoordeling"
        return "compleet_zonder_literatuur_en_beoordeling"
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
    if "quality_rounds_needed" in report:
        print(f"Kwaliteitsrondes nodig (uitvoering+interpretatie): {report['quality_rounds_needed']}")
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
