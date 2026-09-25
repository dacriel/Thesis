import os
import sys
import json
import time
import glob
from pathlib import Path
from datetime import datetime

from llm_providers import get_usage_log, summarize_usage_by_stage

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
from formulate_research_programme import (                                           # noqa: E402
    formulate_research_programme, save_research_programme,
)
from design_experiment import design_experiment, validate_experiment_design, revise_experiment_design  # noqa: E402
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
                          latex_zip_path: str | None = None,
                          folder: str = "final_output") -> str:
    """
    Bundelt de eindresultaten van een run -- het thesisdocument, het LaTeX-
    project (sinds 9 september 2026), en het beoordelingsrapport -- samen in
    één map, zodat je niet doorheen 6 losse output-mappen (data/,
    execution/output/, ..., grading/output/) hoeft te zoeken om het eindresultaat
    te vinden. De onderliggende, gedetailleerde output van elke stage blijft OOK
    gewoon op zijn eigen plek staan (dit is een kopie/bundel, geen verplaatsing)
    -- dat blijft het volledige audit-spoor.
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = topic.replace(" ", "_").replace("/", "_")
    package_dir = os.path.join(folder, f"{safe_topic}_{timestamp}")
    os.makedirs(package_dir, exist_ok=True)

    # Thesisdocument + eventuele bijhorende figu(u)r(en) (zelfde bestandsnaam als
    # het origineel, anders breekt de relatieve Markdown-afbeeldingsverwijzing).
    thesis_dir = os.path.dirname(thesis_md_path)
    thesis_basename = os.path.splitext(os.path.basename(thesis_md_path))[0]
    shutil.copyfile(thesis_md_path, os.path.join(package_dir, "thesis.md"))
    thesis_json_path = os.path.join(thesis_dir, f"{thesis_basename}.json")
    if os.path.isfile(thesis_json_path):
        shutil.copyfile(thesis_json_path, os.path.join(package_dir, "thesis_full_data.json"))
    # Bij 1 experiment: "<basename>_plot.png". Bij meerdere: "<basename>_plot_exp1.png",
    # "..._plot_exp2.png", enz. (zie write_thesis_chapters.py, _build_appendices_
    # and_figures()) -- glob dus ALLE varianten i.p.v. te veronderstellen dat er
    # maar 1 bestaat.
    for plot_candidate in glob.glob(os.path.join(thesis_dir, f"{thesis_basename}_plot*.png")):
        # In thesis.md wordt de figuur nog naar de OUDE bestandsnaam verwezen --
        # kopieer dus onder dezelfde naam zodat de afbeelding ook hier zichtbaar blijft.
        shutil.copyfile(plot_candidate, os.path.join(package_dir, os.path.basename(plot_candidate)))

    # LaTeX-project (zip, klaar om in Overleaf te importeren) -- optioneel,
    # save_thesis_chapters() geeft None terug als het bouwen ervan zelf faalde.
    if latex_zip_path and os.path.isfile(latex_zip_path):
        shutil.copyfile(latex_zip_path, os.path.join(package_dir, "thesis_latex.zip"))

    # Beoordelingsrapport: leesbare Markdown + de volledige JSON.
    grading_md = render_grading_markdown(topic, grading)
    with open(os.path.join(package_dir, "grading_report.md"), "w", encoding="utf-8") as f:
        f.write(grading_md)
    with open(os.path.join(package_dir, "grading_report_full_data.json"), "w", encoding="utf-8") as f:
        json.dump({"topic": topic, "generated_at": datetime.now().isoformat(), "grading": grading},
                   f, indent=2, ensure_ascii=False)

    print(f"\nEindpakket (thesis + beoordeling) samengesteld in: {package_dir}")
    return package_dir


def _design_and_validate_from_hypothesis(topic: str, hypothesis: str, max_revision_rounds: int) -> dict:
    """
    Zelfde ontwerp-en-hervalideer-lus als design_and_validate_experiment() in
    design_experiment.py, maar vertrekkend van een AL GEGEVEN hypothese i.p.v.
    er zelf één te formuleren via formulate_hypothesis() -- bij een
    onderzoeksprogramma (zie formulate_research_programme.py) is de hypothese
    al bepaald, als onderdeel van een SAMENHANGEND setje deelhypotheses; die
    mag hier niet vervangen worden door een nieuwe, ongerelateerde hypothese.
    """
    spec = design_experiment(topic, hypothesis)
    process_log = []
    round_num = 0

    while True:
        validation = validate_experiment_design(spec)
        process_log.append({"round": round_num, "spec": spec, "validation": validation})
        print(f"  Ronde {round_num}: overall_verdict {validation['overall_verdict']}")

        if validation["overall_verdict"] == "APPROVED":
            return {"final_spec": spec, "final_validation": validation,
                    "rounds_needed": round_num, "fully_approved": True, "process_log": process_log}
        if round_num >= max_revision_rounds:
            return {"final_spec": spec, "final_validation": validation,
                    "rounds_needed": round_num, "fully_approved": False, "process_log": process_log}

        spec = revise_experiment_design(topic, spec, validation)
        round_num += 1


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


_FIDELITY_RANK = {"volledig": 3, "gedeeltelijk": 2, "sterk_vereenvoudigd": 1, "n.v.t._mislukt": 0}


def _quality_rank(exec_report: dict, interpretation: dict) -> tuple:
    """
    Rangschikt één kwaliteitsronde -- gebruikt om, ALS geen enkele ronde de
    kwaliteitspoort haalt, alsnog de BESTE ronde te kiezen i.p.v. blindelings de
    LAATSTE (bug gevonden via een echte testrun 8 september 2026: ronde 1 had een
    geslaagde uitvoering met een gedeeltelijk trouw, verworpen resultaat; ronde 2
    liep volledig vast op timeouts, zonder enige output -- en de oude code gebruikte
    dan toch die volledig mislukte ronde 2 voor de thesis, gewoon omdat ze het
    laatst kwam). Een volledig mislukte uitvoering (geen output.json) is ALTIJD
    slechter dan elke geslaagde uitvoering, ongeacht hoe onvolledig die was.
    """
    if not exec_report["success"]:
        return (0, 0, 0)
    fidelity = interpretation["fidelity_to_specification"]["assessment"]
    verdict_conclusive = interpretation["hypothesis_verdict"]["verdict"] != "niet_conclusief"
    return (1, _FIDELITY_RANK.get(fidelity, 0), int(verdict_conclusive))


def _run_execution_and_interpretation_with_quality_loop(
    report: dict, topic: str, spec: dict, max_attempts: int, timeout: int,
    allow_network: bool, max_quality_rounds: int, stage_prefix: str = "experiment_",
) -> tuple[dict | None, dict | None, list]:
    """
    Draait uitvoering + interpretatie samen, en herhaalt (met feedback) zolang
    _quality_gate_passed() niet gehaald wordt, tot max_quality_rounds extra
    pogingen. Slaat ELKE ronde gewoon op zoals voorheen (save_execution_report/
    save_interpretation).

    Haalt GEEN ENKELE ronde de kwaliteitspoort, dan wordt niet zomaar de LAATSTE
    ronde gebruikt -- die kan, door de aard van "opnieuw proberen", net SLECHTER
    zijn dan een eerdere ronde (bv. een eerdere geslaagde-maar-onvolledige poging
    gevolgd door een latere ronde die volledig vastloopt op timeouts). In plaats
    daarvan wordt de BESTE ronde tot nu toe bijgehouden (zie _quality_rank()) en
    die teruggegeven als geen enkele ronde slaagde.

    stage_prefix: voorvoegsel voor de stage-namen in 'report' -- bij een
    onderzoeksprogramma met meerdere deelexperimenten (zie run_full_pipeline())
    moet elk deelexperiment zijn EIGEN stage-namen krijgen (bv. "experiment_1_"),
    anders overschrijven ze elkaar in 'report["stages"]'.

    Geeft (exec_report, interpretation, quality_log) terug -- de aanroeper
    beslist zelf hoe/waar dat bijgehouden wordt (relevant bij meerdere
    deelexperimenten, die elk hun eigen quality_log nodig hebben i.p.v. één
    gedeeld report["quality_loop"]).
    """
    exec_report, interpretation = None, None
    fidelity_feedback, previous_code = None, None
    quality_log = []
    best_exec_report, best_interpretation, best_rank = None, None, None

    for quality_round in range(max_quality_rounds + 1):
        suffix = "" if quality_round == 0 else f"_kwaliteitsronde{quality_round}"
        exec_name = f"{stage_prefix}execution{suffix}"
        interp_name = f"{stage_prefix}interpretation{suffix}"

        if quality_round > 0:
            print(f"\n>>> Kwaliteitsronde {quality_round}/{max_quality_rounds}: "
                  f"vorige poging niet goed genoeg, nieuwe poging met feedback...")

        exec_report = _stage(report, exec_name, run_experiment_with_retries, spec,
                              max_attempts=max_attempts, timeout=timeout, allow_network=allow_network,
                              fidelity_feedback=fidelity_feedback, previous_code=previous_code)
        if exec_report is None:
            return None, None, quality_log

        exec_path = save_execution_report(exec_report)
        report["stages"][exec_name]["path"] = exec_path
        report["stages"][exec_name]["experiment_succeeded"] = exec_report["success"]
        report["stages"][exec_name]["attempts_made"] = exec_report["attempts_made"]

        interpretation = _stage(report, interp_name, interpret_results, exec_report)
        if interpretation is None:
            return exec_report, None, quality_log

        interp_path = save_interpretation(topic, exec_report, interpretation)
        report["stages"][interp_name]["path"] = interp_path
        report["stages"][interp_name]["hypothesis_verdict"] = interpretation["hypothesis_verdict"]["verdict"]
        report["stages"][interp_name]["fidelity"] = interpretation["fidelity_to_specification"]["assessment"]

        quality_log.append({
            "round": quality_round,
            "fidelity": interpretation["fidelity_to_specification"]["assessment"],
            "hypothesis_verdict": interpretation["hypothesis_verdict"]["verdict"],
        })

        rank = _quality_rank(exec_report, interpretation)
        if best_rank is None or rank > best_rank:
            best_exec_report, best_interpretation, best_rank = exec_report, interpretation, rank

        if _quality_gate_passed(interpretation):
            print(f"\nKwaliteitspoort gehaald (ronde {quality_round}): trouw aan specificatie "
                  f"'volledig', hypothese-oordeel conclusief.")
            break

        if quality_round == max_quality_rounds:
            if best_exec_report is not exec_report:
                print(f"\nWAARSCHUWING: kwaliteitspoort niet gehaald na {max_quality_rounds + 1} "
                      f"ronde(s) -- de LAATSTE poging was slechter dan een eerdere ronde (bv. volledig "
                      f"vastgelopen na een eerdere gedeeltelijk geslaagde poging), dus wordt de BESTE "
                      f"ronde tot nu toe gebruikt voor de thesishoofdstukken i.p.v. de laatste.")
                # Annotatie op de LAATSTE quality_log-entry (niet een nieuwe losse
                # entry -- die zou "round" missen en quality_log[-1]["round"]
                # verderop laten crashen).
                quality_log[-1]["note"] = ("laatste ronde was slechter dan een eerdere ronde; "
                                            "de beste ronde tot nu toe werd alsnog gebruikt")
                exec_report, interpretation = best_exec_report, best_interpretation
            else:
                print(f"\nWAARSCHUWING: kwaliteitspoort niet gehaald na {max_quality_rounds + 1} "
                      f"ronde(s) -- de beste (tevens laatste) poging wordt toch gebruikt voor de "
                      f"thesishoofdstukken.")
            break

        print(f"\nKwaliteitspoort NIET gehaald (trouw: "
              f"{interpretation['fidelity_to_specification']['assessment']}, hypothese-oordeel: "
              f"{interpretation['hypothesis_verdict']['verdict']}).")
        fidelity_feedback = _build_fidelity_feedback(interpretation)
        successful_attempt = next((a for a in exec_report["attempts_log"] if a["success"]), None)
        previous_code = successful_attempt["code"] if successful_attempt else None

    return exec_report, interpretation, quality_log


# ---------------------------------------------------------
# De volledige pipeline
# ---------------------------------------------------------

def run_full_pipeline(topic: str, max_results: int = 4, category: str | None = None,
                       max_revision_rounds: int = 2, max_attempts: int = 4,
                       timeout: int = 300, allow_network: bool = True,
                       max_quality_rounds: int = 2, max_experiments: int = 3,
                       skip_literature: bool = False) -> dict:
    pipeline_start = time.time()
    report = {
        "topic": topic,
        "started_at": datetime.now().isoformat(),
        "stages": {},
    }

    print(f"\n{'#' * 80}\nVOLLEDIGE PIPELINE STARTEN VOOR: {topic}\n{'#' * 80}")

    # --- Deel 1: literatuurstudie (nooit blokkerend voor het experiment) ---
    # skip_literature: bewust, op vraag van de student, voor gerichte hertests
    # van een onderwerp waar de literatuur al eerder gegenereerd werd en enkel
    # de latere stages (experiment-ontwerp/-uitvoering) opnieuw getest moeten
    # worden -- bespaart de literatuurkost zonder die data te verliezen (staat
    # al in data/outlines, data/papers, data/chapters van eerdere runs).
    if skip_literature:
        print("\nLiteratuurstudie overgeslagen (--skip-literature) — het experiment "
              "kan hier zonder literatuurgrond verder (zie formulate_hypothesis.py).")
    else:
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

    # --- Deel 2: onderzoeksprogramma (WEL blokkerend: zonder programma is er
    # niets om uit te voeren). Vervangt de vroegere "1 hypothese"-stap door een
    # onderzoeksprogramma van 1 tot max_experiments SAMENHANGENDE
    # deelhypotheses, in één keer geformuleerd (zie formulate_research_
    # programme.py). max_experiments is een BOVENGRENS, geen verplicht aantal
    # — het model kiest zelf of dit onderwerp beter past bij één (rijker)
    # experiment of bij meerdere kleinere, samenhangende deelexperimenten,
    # zodat niet elke thesis kunstmatig dezelfde vorm krijgt. ---
    programme = _stage(report, "research_programme", formulate_research_programme,
                        topic, max_hypotheses=max_experiments)

    if programme is None:
        return _finish(report, pipeline_start,
                        note="Geen onderzoeksprogramma kunnen genereren — pipeline stopt hier.")

    programme_path = save_research_programme(programme)
    report["stages"]["research_programme"]["path"] = programme_path
    report["stages"]["research_programme"]["overarching_question"] = programme["overarching_question"]

    # --- Deel 3+4: per deelhypothese, ontwerp + kwaliteitslus (uitvoering +
    # interpretatie). Eén mislukt deelexperiment stopt de andere NIET -- zelfde
    # "geen enkel single point of failure"-filosofie als de rest van deze
    # pipeline. Pas als ALLE deelexperimenten mislukken, stopt de pipeline. ---
    experiments = []
    for i, h_entry in enumerate(programme["hypotheses"], start=1):
        prefix = f"experiment_{i}_"
        print(f"\n{'#' * 80}\nDEELEXPERIMENT {i}/{len(programme['hypotheses'])}: {h_entry['hypothesis']}\n{'#' * 80}")

        design_result = _stage(report, f"{prefix}design", _design_and_validate_from_hypothesis,
                                topic, h_entry["hypothesis"], max_revision_rounds)
        if design_result is None:
            print(f"Deelexperiment {i} overgeslagen: geen specificatie kunnen genereren.")
            continue

        report["stages"][f"{prefix}design"]["rounds_needed"] = design_result["rounds_needed"]
        report["stages"][f"{prefix}design"]["fully_approved"] = design_result["fully_approved"]
        spec = design_result["final_spec"]

        if not design_result["fully_approved"]:
            print(f"WAARSCHUWING: specificatie voor deelexperiment {i} niet volledig goedgekeurd, "
                  f"wordt toch uitgevoerd.")

        exec_report, interpretation, quality_log = _run_execution_and_interpretation_with_quality_loop(
            report, topic, spec, max_attempts=max_attempts, timeout=timeout,
            allow_network=allow_network, max_quality_rounds=max_quality_rounds, stage_prefix=prefix,
        )
        if exec_report is None or interpretation is None:
            print(f"Deelexperiment {i} overgeslagen: geen bruikbaar uitvoerings-/interpretatieverslag.")
            continue

        # Aparte, ééndelige samenvattings-stage per deelexperiment (naast de
        # per-kwaliteitsronde "{prefix}execution"/"{prefix}interpretation"-stages
        # die _run_execution_and_interpretation_with_quality_loop() al zet) --
        # zodat grade_thesis.py's _load_process_context() niet zelf door alle
        # rondes hoeft te zoeken om "hoeveel rondes waren er nodig" te weten.
        report["stages"][f"{prefix}quality_loop"] = {
            "status": "ok",
            "rounds_needed": quality_log[-1]["round"] if quality_log else 0,
            "quality_log": quality_log,
        }

        experiments.append({
            "index": i,
            "hypothesis_entry": h_entry,
            "spec": spec,
            "exec_report": exec_report,
            "interpretation": interpretation,
            "quality_rounds_needed": quality_log[-1]["round"] if quality_log else 0,
        })

    report["experiments_succeeded"] = len(experiments)
    report["experiments_planned"] = len(programme["hypotheses"])

    if not experiments:
        return _finish(report, pipeline_start,
                        note="Geen enkel deelexperiment kon uitgevoerd en geïnterpreteerd worden "
                             "— pipeline stopt hier.")

    # --- Deel 5: synthese naar thesishoofdstukken, over ALLE geslaagde
    # deelexperimenten heen (zie write_thesis_chapters(): dit schrijft één
    # samenhangend document, geen los-van-elkaar-staande stukken) ---
    md_path = None
    latex_zip_path = None
    chapters = _stage(report, "thesis_chapters", write_thesis_chapters, topic,
                       programme=programme, experiments=experiments)
    if chapters is not None:
        md_path, json_path, latex_zip_path = save_thesis_chapters(chapters)
        report["stages"]["thesis_chapters"]["md_path"] = md_path
        report["stages"]["thesis_chapters"]["json_path"] = json_path
        report["stages"]["thesis_chapters"]["latex_zip_path"] = latex_zip_path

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
                                  topic, md_path, grading, latex_zip_path)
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
        partial = report.get("experiments_succeeded", 0) < report.get("experiments_planned", 0)
        suffix = "_gedeeltelijke_experimenten" if partial else ""
        if graded and has_literature:
            return "compleet" + suffix
        if graded:
            return "compleet_zonder_literatuur" + suffix
        if has_literature:
            return "compleet_zonder_beoordeling" + suffix
        return "compleet_zonder_literatuur_en_beoordeling" + suffix
    if report.get("experiments_succeeded", 0) > 0:
        return "gedeeltelijk_geen_thesishoofdstukken"
    if stages.get("research_programme", {}).get("status") == "ok":
        return "gedeeltelijk_geen_enkel_experiment_geslaagd"
    return "mislukt"


def _finish(report: dict, pipeline_start: float, note: str | None = None) -> dict:
    report["finished_at"] = datetime.now().isoformat()
    report["total_duration_seconds"] = round(time.time() - pipeline_start, 2)
    report["final_status"] = _determine_final_status(report)
    # Tijd/tokenverbruik per stage (evaluatiepunt A) -- gelogd via de
    # transparante client-wrapper in llm_providers.py, hier enkel opgehaald
    # en meegenomen in het verslag; geen impact op de pipeline zelf.
    report["stage_usage"] = summarize_usage_by_stage(get_usage_log())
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
    if "experiments_planned" in report:
        print(f"Deelexperimenten geslaagd: {report['experiments_succeeded']}/{report['experiments_planned']}")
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
    args = sys.argv[1:]
    skip_literature = "--skip-literature" in args
    if skip_literature:
        args.remove("--skip-literature")
    topic = args[0] if args else "graph coloring algorithm optimization"
    run_full_pipeline(topic, skip_literature=skip_literature)
