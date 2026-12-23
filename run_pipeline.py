import os
import sys
import json
import time
import glob
from pathlib import Path
from datetime import datetime

from llm_providers import (get_usage_log, summarize_usage_by_stage, resolved_stage_models,  # noqa: E402
                           estimate_cost_usd, cost_report)
import paths  # noqa: E402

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
# Het gaat NOOIT over of de hypothese bevestigd werd (sinds 29 oktober 2026 haalt ook "gedeeltelijk" trouw de
# poort als ELKE afwijking volgens de rechter de conclusie niet kan raken en de meting geldig is, zie
# interpret_results.quality_gate; die afwijkingen worden dan als beperking gerapporteerd). Een VERWORPEN hypothese
# is een geldig, eerlijk wetenschappelijk resultaat — opnieuw loopen tot de
# hypothese wél bevestigd wordt zou neerkomen op resultaten "shoppen"
# (p-hacking), en dat zou net de eerlijkheidsfilosofie ondermijnen die de rest
# van dit project bewaakt (zie interpret_results.py, thesis_writing/...).
# Zie _quality_gate_passed() hieronder voor de exacte, letterlijke grens.
# ---------------------------------------------------------

THESIS_ROOT = Path(__file__).resolve().parent
for _sub in ["literature", "research_design", "sandbox", "execution", "interpretation", "thesis_writing", "grading"]:
    sys.path.insert(0, str(THESIS_ROOT / _sub))

# Zie interpretation/interpret_results.py voor waarom dit nodig is: de Windows-
# console-encoding kan anders crashen op bepaalde Unicode-tekens in AI-tekst.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from generate_outline import generate_outline, save_outline                          # noqa: E402
from run_chapter_pipeline import run_pipeline_for_outline                            # noqa: E402
from generate_chapter import (                                                       # noqa: E402
    load_chapter_data, build_paper_registry, write_full_chapter, build_evidence_table, save_evidence_table,
)
from literature_chapter import format_references, save_chapter                       # noqa: E402
from formulate_research_programme import (                                           # noqa: E402
    formulate_research_programme, save_research_programme,
)
from design_experiment import design_experiment, validate_experiment_design, revise_experiment_design  # noqa: E402
from research_director import decide_next_step, apply_decision, summarize_attempt  # noqa: E402
from execute_experiment import run_experiment_with_retries, save_execution_report    # noqa: E402
from interpret_results import interpret_results, save_interpretation, quality_gate   # noqa: E402
from write_thesis_chapters import write_thesis_chapters, save_thesis_chapters        # noqa: E402
from grade_thesis import grade_thesis, save_grading_report, render_grading_markdown  # noqa: E402
import shutil                                                                        # noqa: E402


# ---------------------------------------------------------
# Kleine helper: elke stage uniform timen + falen opvangen + loggen, zonder de
# rest van de pipeline mee te laten crashen
# ---------------------------------------------------------

# ---------------------------------------------------------
# Hervatten (checkpoints). Elke GESLAAGDE stage schrijft zijn resultaat weg in
# outputs/runs/checkpoints/<run_id>/<stage>.json. Crasht of stopt een run (bv. na een
# agent-uitvoering van een uur), dan hervat `python run_pipeline.py --resume <run_id>` en worden
# geslaagde stages overgeslagen: hun opgeslagen resultaat wordt hergebruikt en de beslissingen
# daaruit (kwaliteitspoort, volgende deelexperiment) lopen opnieuw hetzelfde. Mislukte stages
# worden gewoon opnieuw geprobeerd. Granulariteit = stage: crasht de agent MIDDEN in een uitvoering,
# dan begint enkel dat deelexperiment opnieuw (een agent-crash NA een geslaagde eindrun levert al
# een geslaagd rapport op, zie agent_executor.py). Zonder 'run_id' in het rapport (bv. de
# testbank) doet dit niets.
# ---------------------------------------------------------

CHECKPOINT_ROOT = paths.CHECKPOINTS


def _ckpt_file(report: dict, name: str) -> str | None:
    if not report.get("run_id"):
        return None
    return os.path.join(CHECKPOINT_ROOT, report["run_id"], f"{name}.json")


def _ckpt_load(report: dict, name: str) -> dict | None:
    path = _ckpt_file(report, name)
    if path and os.path.isfile(path):
        try:
            with open(path, encoding="utf-8") as f:
                return json.load(f)
        except (OSError, json.JSONDecodeError):
            return None
    return None


def _ckpt_save(report: dict, name: str, result) -> None:
    path = _ckpt_file(report, name)
    if not path:
        return
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"stage_info": report["stages"][name], "result": result}, f, ensure_ascii=False)
    except (TypeError, OSError) as e:
        print(f"  (checkpoint voor '{name}' niet opgeslagen: {e}; deze stage wordt bij hervatten opnieuw uitgevoerd)")


def _finalize(report: dict, name: str, **extras) -> None:
    """Zet extra velden (paden, samenvattende cijfers) op de stage-info en werk het checkpoint bij."""
    report["stages"][name].update(extras)
    path = _ckpt_file(report, name)
    if path and os.path.isfile(path):
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
            data["stage_info"] = {k: v for k, v in report["stages"][name].items() if k != "resumed"}
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False)
        except (OSError, json.JSONDecodeError):
            pass


def _save_once(report: dict, name: str, save_fn):
    """Slaat een resultaat op via save_fn(), tenzij de stage uit een checkpoint kwam (dan bestaat het
    bestand al: hergebruik het opgeslagen pad i.p.v. een duplicaat te schrijven)."""
    info = report["stages"].get(name, {})
    if info.get("resumed") and info.get("path"):
        return info["path"]
    return save_fn()


def _stage(report: dict, name: str, fn, *args, **kwargs):
    ck = _ckpt_load(report, name)
    if ck is not None:
        print(f"\n{'=' * 80}\nSTAGE: {name}\n{'=' * 80}\n-> HERVAT uit checkpoint (niet opnieuw uitgevoerd)")
        info = dict(ck["stage_info"])
        info["resumed"] = True
        report["stages"][name] = info
        return ck["result"]
    print(f"\n{'=' * 80}\nSTAGE: {name}\n{'=' * 80}")
    start = time.time()
    n_calls_before = len(get_usage_log())
    try:
        result = fn(*args, **kwargs)
        duration = round(time.time() - start, 2)
        report["stages"][name] = {"status": "ok", "duration_seconds": duration,
                                  **_stage_llm_usage(n_calls_before)}
        _ckpt_save(report, name, result)
        print(f"-> OK ({duration}s{_cost_suffix(report['stages'][name])})")
        return result
    except Exception as e:
        duration = round(time.time() - start, 2)
        report["stages"][name] = {"status": "mislukt", "duration_seconds": duration, "error": str(e),
                                  **_stage_llm_usage(n_calls_before)}
        print(f"-> MISLUKT na {duration}s{_cost_suffix(report['stages'][name])}: {e}")
        return None


def _stage_llm_usage(n_calls_before: int) -> dict:
    """LLM-verbruik van deze ene pipeline-stage (27 okt 2026). Het staat in de stage-info en dus in het
    checkpoint, zodat de totale kost na een hervatting nog klopt: vroeger telde het run-verslag enkel de
    aanroepen van het laatste proces (bij de run van 26 okt ontbraken zo de literatuur en experiment 1)."""
    calls = get_usage_log()[n_calls_before:]
    if not calls:
        return {}
    cost = estimate_cost_usd(calls)
    out = {"llm_calls": len(calls),
           "prompt_tokens": sum(c.get("prompt_tokens", 0) for c in calls),
           "completion_tokens": sum(c.get("completion_tokens", 0) for c in calls),
           "cost_usd": cost["usd"]}
    if cost["unpriced_models"]:
        out["unpriced_models"] = cost["unpriced_models"]
    return out


def _cost_suffix(info: dict) -> str:
    return f", ~${info['cost_usd']:.2f}" if info.get("cost_usd") else ""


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
    chapter_path = save_chapter(outline["main_topic"], full_chapter, folder=paths.CHAPTERS)
    # Bewijstabel naast het hoofdstuk: daarop steunt het onderzoeksprogramma (zie generate_chapter.py).
    save_evidence_table(chapter_path, build_evidence_table(registry))
    return chapter_path


def _grade_generated_thesis(topic: str, md_path: str) -> dict:
    """Leest het net opgeslagen, samengevoegde thesisdocument terug in en laat
    het beoordelen door grade_thesis() -- puur een dunne wrapper zodat dit als
    één _stage()-aanroep past."""
    with open(md_path, encoding="utf-8") as f:
        thesis_text = f.read()
    return grade_thesis(topic, thesis_text)


def _build_final_package(topic: str, thesis_md_path: str, grading: dict,
                          latex_zip_path: str | None = None,
                          folder: str = paths.FINAL) -> str:
    """
    Bundelt de eindresultaten van een run -- het thesisdocument, het LaTeX-
    project (sinds 9 september 2026), en het beoordelingsrapport -- samen in
    één map, zodat je niet doorheen 6 losse output-mappen (outputs/literature/,
    outputs/execution/, ..., outputs/grading/) hoeft te zoeken om het eindresultaat
    te vinden. De onderliggende, gedetailleerde output van elke stage blijft OOK
    gewoon op zijn eigen plek staan (dit is een kopie/bundel, geen verplaatsing)
    -- dat blijft het volledige audit-spoor.
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = topic.replace(" ", "_").replace("/", "_")
    # Korte namen binnen het pakket (27 okt 2026, gevonden door de dry run): Windows staat lange paden standaard
    # niet toe (LongPathsEnabled=0), en "<map met volledig onderwerp>/<volledig onderwerp>_plot_exp1.png" was
    # bij dit onderwerp 343 tekens -- het eindpakket faalde dan.
    package_dir = os.path.join(folder, f"{safe_topic[:60]}_{timestamp}")
    os.makedirs(package_dir, exist_ok=True)

    thesis_dir = os.path.dirname(thesis_md_path)
    thesis_basename = os.path.splitext(os.path.basename(thesis_md_path))[0]
    with open(thesis_md_path, encoding="utf-8") as f:
        thesis_md = f.read()
    thesis_json_path = os.path.join(thesis_dir, f"{thesis_basename}.json")
    if os.path.isfile(thesis_json_path):
        shutil.copyfile(thesis_json_path, os.path.join(package_dir, "thesis_full_data.json"))
    # Bij 1 experiment: "<basename>_plot.png". Bij meerdere: "<basename>_plot_exp1.png",
    # "..._plot_exp2.png", enz. (zie write_thesis_chapters.py, _build_appendices_
    # and_figures()) -- glob dus ALLE varianten i.p.v. te veronderstellen dat er
    # maar 1 bestaat. In het pakket krijgen ze een korte naam ("plot_exp1.png") en de verwijzingen in
    # thesis.md worden mee aangepast.
    for plot_candidate in glob.glob(os.path.join(thesis_dir, f"{thesis_basename}_plot*.png")):
        long_name = os.path.basename(plot_candidate)
        short_name = long_name[len(thesis_basename) + 1:]
        shutil.copyfile(plot_candidate, os.path.join(package_dir, short_name))
        thesis_md = thesis_md.replace(f"]({long_name})", f"]({short_name})")
    with open(os.path.join(package_dir, "thesis.md"), "w", encoding="utf-8") as f:
        f.write(thesis_md)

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


def _design_and_validate_from_hypothesis(topic: str, hypothesis: str, max_revision_rounds: int,
                                         design_context: str | None = None) -> dict:
    """
    Zelfde ontwerp-en-hervalideer-lus als design_and_validate_experiment() in
    design_experiment.py, maar vertrekkend van een AL GEGEVEN hypothese i.p.v.
    er zelf één te formuleren via formulate_hypothesis() -- bij een
    onderzoeksprogramma (zie formulate_research_programme.py) is de hypothese
    al bepaald, als onderdeel van een SAMENHANGEND setje deelhypotheses; die
    mag hier niet vervangen worden door een nieuwe, ongerelateerde hypothese.

    design_context: bij een "redesign" (zie research_director.py) wat er aan de vorige opzet misging.
    """
    spec = design_experiment(topic, hypothesis, context=design_context)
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


def _protocol_reference(experiments: list[dict]) -> dict | None:
    """Het meest recente experiment met een GELDIGE meting: zijn opzet is het referentieprotocol voor het
    volgende (27 okt 2026). In de eerste adaptieve run ontwierp elk experiment alles opnieuw (5000 vs 3000
    beelden, een ander CNN, 8 vs 30 epochs), waardoor de resultaten niet naast elkaar te leggen waren."""
    for exp in reversed(experiments):
        interp = exp.get("interpretation") or {}
        valid = (interp.get("measurement_validity") or {}).get("valid", True)
        if valid and interp.get("hypothesis_verdict", {}).get("verdict") != "niet_conclusief":
            return exp
    return None


def _successful_code(exec_report: dict) -> str | None:
    attempt = next((a for a in reversed(exec_report.get("attempts_log") or []) if a.get("success")), None)
    return attempt["code"] if attempt else None


def _protocol_context(ref: dict) -> str:
    """Ontwerpcontext: hergebruik de opzet van experiment ref en varieer enkel de factor van de hypothese."""
    from convergence import convergence_summary
    from llm_text import compact_output
    spec, out = ref["spec"], (ref["exec_report"].get("final_output") or {})
    settings = {k: out[k] for k in ("experiment", "config", "settings", "setup") if k in out}
    conv = convergence_summary(out)
    lines = [
        f"REFERENTIEPROTOCOL: dit programma bouwt voort op experiment {ref['index']} (geldige meting). Om de "
        f"experimenten vergelijkbaar te houden, HERGEBRUIK je zijn opzet: dezelfde dataset en subsetgrootte(s), "
        f"dezelfde splitsing, hetzelfde model, dezelfde trainingsprocedure (optimizer, learning rate, early "
        f"stopping, epoch-plafond), hetzelfde aantal seeds en dezelfde statistische aanpak. Wijzig ENKEL wat de "
        f"nieuwe hypothese zelf onderzoekt. Moet er toch meer veranderen, zet dan in de specificatie een veld "
        f"\"protocol_changes\": een lijst met elke wijziging t.o.v. experiment {ref['index']} en waarom die nodig is.",
        f"Hypothese van experiment {ref['index']}: {spec.get('hypothesis')}",
        f"Gebruikte data (zoals gerapporteerd): {out.get('dataset_used')}",
        "Stappen van experiment {0}:\n{1}".format(ref["index"], "\n".join(spec.get("steps") or [])),
    ]
    if settings:
        lines.append(f"Effectieve instellingen (uit de output): {compact_output(settings, max_chars=3000)}")
    if conv:
        lines.append("Convergentie: " + "; ".join(f"{r['condition']}: plafond {r['max_epochs']}, {r['at_cap']}/"
                                                  f"{r['runs']} runs tegen het plafond" for r in conv))
    return "\n".join(lines)


def _redesign_context(previous_attempt: dict, current: dict) -> str:
    """Wat er aan de vorige opzet misging, voor een "redesign" van dezelfde hypothese."""
    parts = ["Dit is een HERONTWERP. Een vorig experiment voor exact deze hypothese leverde GEEN geldige "
             "meting op, dus er is nog geen resultaat. Ontwerp een opzet die de volgende problemen oplost:"]
    for key, label in (("fidelity_explanation", "Trouw aan de specificatie"),
                       ("measurement_validity", "Geldigheid van de meting"), ("outcome", "Uitkomst")):
        if previous_attempt.get(key):
            parts.append(f"- {label}: {previous_attempt[key]}")
    if previous_attempt.get("limitations"):
        parts.append("- Beperkingen: " + "; ".join(previous_attempt["limitations"]))
    if current.get("redesign_guidance"):
        parts.append(f"- Richtlijn van de onderzoeksdirecteur: {current['redesign_guidance']}")
    return "\n".join(parts)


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
    gate = interpretation.get("quality_gate") or quality_gate(interpretation)
    return bool(gate["passed"])


def _build_fidelity_feedback(interpretation: dict) -> str:
    """Feedback voor de volgende kwaliteitsronde: waarom de gate niet gehaald werd (trouw aan de spec
    en/of een niet-geldige meting), zo concreet mogelijk."""
    fidelity = interpretation["fidelity_to_specification"]
    verdict = interpretation["hypothesis_verdict"]
    limitations = interpretation.get("limitations") or []
    gaps = [f"stap {c.get('step')} ({c.get('status')}): {c.get('evidence', '')}"
            for c in (interpretation.get("step_checklist") or [])
            if isinstance(c, dict) and c.get("status") not in ("geimplementeerd", "niet_nodig")]
    undeclared = [u for u in (interpretation.get("undeclared_deviations") or []) if u]
    mv = interpretation.get("measurement_validity") or {}

    parts = [f"Een vorige poging voor dit experiment haalde de kwaliteitspoort niet "
             f"(trouw aan de specificatie: '{fidelity['assessment']}', hypothese-oordeel: "
             f"'{verdict['verdict']}'). {fidelity['explanation']}"]
    if gaps:
        parts.append(f"Niet (volledig) uitgevoerde stappen: {' | '.join(gaps)}.")
    if undeclared:
        parts.append(f"Niet-gemelde afwijkingen in de code: {'; '.join(undeclared)}.")
    if mv.get("valid") is False:
        bad = [f"{c.get('check')}: {c.get('observed')}" for c in (mv.get("checks") or [])
               if isinstance(c, dict) and c.get("ok") is False]
        parts.append(f"De METING was niet geldig genoeg voor een conclusie ({mv.get('explanation', '')}"
                     + (f"; mislukte controles: {'; '.join(bad)}" if bad else "")
                     + "). Zorg dat de modellen echt geleerd hebben (baseline duidelijk boven kans, "
                       "training tot convergentie) en voeg sanity checks toe.")
    if limitations:
        parts.append(f"Gerapporteerde beperkingen: {'; '.join(limitations)}.")
    parts.append("Deze nieuwe poging MOET elke stap uit de specificatie ECHT implementeren en een "
                 "geldige meting opleveren. Gebruik geen kortere weg of placeholder enkel om "
                 "output.json te kunnen wegschrijven.")
    return " ".join(parts)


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


def _keep_best_after_crash(quality_log: list, best_exec_report: dict | None,
                           best_interpretation: dict | None, why: str) -> tuple:
    """Een stage crashte midden in de kwaliteitslus. Is er al een eerdere, volledig geïnterpreteerde
    ronde, dan wordt die gebruikt (zelfde logica als 'beste ronde' na de laatste poging); anders
    is er niets bruikbaars en valt het deelexperiment weg, zoals voorheen."""
    if best_exec_report is None or best_interpretation is None:
        return None, None, quality_log
    print(f"\nWAARSCHUWING: {why} -- de beste eerdere ronde wordt gebruikt voor de thesishoofdstukken.")
    quality_log[-1]["note"] = f"{why}; de beste eerdere ronde werd gebruikt"
    return best_exec_report, best_interpretation, quality_log


def _run_execution_and_interpretation_with_quality_loop(
    report: dict, topic: str, spec: dict,
    allow_network: bool, max_quality_rounds: int, stage_prefix: str = "experiment_",
    reference_code: str | None = None,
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
                              allow_network=allow_network,
                              fidelity_feedback=fidelity_feedback, previous_code=previous_code,
                              reference_code=reference_code)
        if exec_report is None:
            # Een CRASH van de stage zelf (geen mislukt experiment -- dat levert gewoon een rapport
            # op). In een latere ronde: de beste eerdere ronde behouden i.p.v. het hele
            # deelexperiment te laten vallen. Vóór 26 okt 2026 gooide dit een geslaagde eerste ronde
            # van 50 minuten weg toen kwaliteitsronde 1 crashte (zie MAX_PREVIOUS_CODE_CHARS).
            return _keep_best_after_crash(quality_log, best_exec_report, best_interpretation,
                                          f"uitvoering van ronde {quality_round} crashte")

        exec_path = _save_once(report, exec_name, lambda: save_execution_report(exec_report))
        _finalize(report, exec_name, path=exec_path, experiment_succeeded=exec_report["success"],
                  attempts_made=exec_report["attempts_made"])

        interpretation = _stage(report, interp_name, interpret_results, exec_report)
        if interpretation is None:
            if best_exec_report is not None:
                return _keep_best_after_crash(quality_log, best_exec_report, best_interpretation,
                                              f"interpretatie van ronde {quality_round} crashte")
            return exec_report, None, quality_log

        interp_path = _save_once(report, interp_name,
                                 lambda: save_interpretation(topic, exec_report, interpretation))
        _finalize(report, interp_name, path=interp_path,
                  hypothesis_verdict=interpretation["hypothesis_verdict"]["verdict"],
                  fidelity=interpretation["fidelity_to_specification"]["assessment"],
                  quality_gate_passed=_quality_gate_passed(interpretation))

        quality_log.append({
            "round": quality_round,
            "fidelity": interpretation["fidelity_to_specification"]["assessment"],
            "hypothesis_verdict": interpretation["hypothesis_verdict"]["verdict"],
            # Wat die ronde rapporteerde: het Method-hoofdstuk moet eerlijk kunnen melden als een latere
            # kwaliteitsronde een ander resultaat gaf (zie thesis_writing/fact_sheet.py, pipeline_facts).
            "answer_excerpt": (interpretation.get("answer_to_research_question") or "")[:400],
            "gate": (interpretation.get("quality_gate") or quality_gate(interpretation)).get("reason"),
        })

        rank = _quality_rank(exec_report, interpretation)
        if best_rank is None or rank > best_rank:
            best_exec_report, best_interpretation, best_rank = exec_report, interpretation, rank

        if _quality_gate_passed(interpretation):
            print(f"\nKwaliteitspoort gehaald (ronde {quality_round}): "
                  f"{(interpretation.get('quality_gate') or quality_gate(interpretation))['reason']}.")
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
              f"{interpretation['hypothesis_verdict']['verdict']}; "
              f"{(interpretation.get('quality_gate') or quality_gate(interpretation))['reason']}).")
        fidelity_feedback = _build_fidelity_feedback(interpretation)
        successful_attempt = next((a for a in exec_report["attempts_log"] if a["success"]), None)
        previous_code = successful_attempt["code"] if successful_attempt else None

    return exec_report, interpretation, quality_log


# ---------------------------------------------------------
# De volledige pipeline
# ---------------------------------------------------------

MAX_TOPIC_CHARS = 140
_FORBIDDEN_IN_FILENAMES = set('<>:"|?*') | {chr(92)}


def check_topic(topic: str) -> None:
    """Het onderwerp komt letterlijk in bestandsnamen (29 okt 2026): Windows weigert < > : " | ? * en een backslash,
    en paden boven 260 tekens (met de mapstructuur ~100 tekens overhead). Stop vóór de eerste API-aanroep."""
    bad = sorted(set(topic) & _FORBIDDEN_IN_FILENAMES)
    if bad:
        raise SystemExit(f"Onderwerp bevat tekens die Windows niet toelaat in bestandsnamen: {bad}. Herformuleer het.")
    if len(topic) > MAX_TOPIC_CHARS:
        raise SystemExit(f"Onderwerp is {len(topic)} tekens; hoogstens {MAX_TOPIC_CHARS} (Windows-padlimiet).")


def run_full_pipeline(topic: str, max_results: int = 5, category: str | None = None,
                       max_revision_rounds: int = 2, allow_network: bool = True,
                       max_quality_rounds: int = 2, max_experiments: int = 3,
                       skip_literature: bool = False, resume_run_id: str | None = None) -> dict:
    check_topic(topic)
    pipeline_start = time.time()
    if resume_run_id:
        run_id = resume_run_id
        print(f"\nHERVATTEN van run {run_id}: geslaagde stages worden overgeslagen.")
    else:
        run_id = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{topic.replace(' ', '_').replace('/', '_')[:60]}"
        # Een NIEUWE run mag nooit per ongeluk de checkpoints van een andere run hergebruiken (twee runs
        # op hetzelfde onderwerp binnen dezelfde seconde kregen vroeger hetzelfde run-id).
        base_id, n = run_id, 2
        while os.path.exists(os.path.join(CHECKPOINT_ROOT, run_id)):
            run_id, n = f"{base_id}_{n}", n + 1
    report = {
        "topic": topic,
        "run_id": run_id,
        "started_at": datetime.now().isoformat(),
        "stages": {},
    }
    os.makedirs(os.path.join(CHECKPOINT_ROOT, run_id), exist_ok=True)
    with open(os.path.join(CHECKPOINT_ROOT, run_id, "_run.json"), "w", encoding="utf-8") as _f:
        json.dump({"topic": topic, "max_results": max_results, "category": category,
                   "max_revision_rounds": max_revision_rounds, "allow_network": allow_network,
                   "max_quality_rounds": max_quality_rounds, "max_experiments": max_experiments,
                   "skip_literature": skip_literature}, _f)
    print(f"Run-id: {run_id}  (hervatten kan met: python run_pipeline.py --resume {run_id})")

    print(f"\n{'#' * 80}\nVOLLEDIGE PIPELINE STARTEN VOOR: {topic}\n{'#' * 80}")

    # --- Deel 1: literatuurstudie (nooit blokkerend voor het experiment) ---
    # skip_literature: bewust, op vraag van de student, voor gerichte hertests
    # van een onderwerp waar de literatuur al eerder gegenereerd werd en enkel
    # de latere stages (experiment-ontwerp/-uitvoering) opnieuw getest moeten
    # worden -- bespaart de literatuurkost zonder die data te verliezen (staat
    # al in outputs/literature/ van eerdere runs).
    if skip_literature:
        print("\nLiteratuurstudie overgeslagen (--skip-literature) — het experiment "
              "kan hier zonder literatuurgrond verder (zie formulate_hypothesis.py).")
    else:
        outline = _stage(report, "literature_outline", generate_outline, topic)
        if outline is not None:
            outline_path = _save_once(report, "literature_outline", lambda: save_outline(outline))
            _finalize(report, "literature_outline", path=outline_path,
                      num_subsections=len(outline["subsections"]))

            index_path = _stage(report, "literature_papers", run_pipeline_for_outline, outline,
                                max_results=max_results, category=category)
            if index_path:
                # Mechanische kwaliteitscijfers van de literatuurstap (zie run_chapter_pipeline.py,
                # compute_literature_metrics()) mee in het run-verslag, voor de procesevaluatie.
                try:
                    with open(index_path, encoding="utf-8") as f:
                        lit_metrics = json.load(f).get("metrics")
                except (OSError, json.JSONDecodeError):
                    lit_metrics = None
                _finalize(report, "literature_papers", path=index_path, metrics=lit_metrics)

            chapter_path = _stage(report, "literature_chapter", _write_and_save_literature_chapter, outline)
            if chapter_path:
                _finalize(report, "literature_chapter", path=chapter_path)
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

    programme_path = _save_once(report, "research_programme", lambda: save_research_programme(programme))
    _finalize(report, "research_programme", path=programme_path,
              overarching_question=programme["overarching_question"])

    # --- Deel 3+4: ADAPTIEF onderzoeksprogramma (sinds 26 okt 2026). De deelhypotheses van het
    # programma zijn een PLAN: de deelexperimenten draaien na elkaar, en na elk experiment beslist de
    # onderzoeksdirecteur (research_director.py) of er gestopt wordt, de volgende geplande hypothese
    # volgt, die vervangen wordt door een vervolghypothese op basis van de resultaten, of -- enkel bij
    # een ONGELDIGE meting -- dezelfde hypothese met een nieuwe opzet herdaan wordt. Het aantal
    # experimenten overschrijdt NOOIT het aantal geplande deelhypotheses. Eén mislukt deelexperiment
    # stopt het programma niet; pas als ER GEEN ENKEL geslaagd is, stopt de pipeline. ---
    planned = [dict(h, origin="planned") for h in programme["hypotheses"]]
    remaining = planned[1:]
    current = planned[0]
    experiments, attempts, decisions = [], [], []
    i = 0
    while current is not None:
        i += 1
        prefix = f"experiment_{i}_"
        print(f"\n{'#' * 80}\nDEELEXPERIMENT {i} (hoogstens {len(planned)}, {current['origin']}): "
              f"{current['hypothesis']}\n{'#' * 80}")

        exec_report, interpretation, gate_passed = None, None, False
        reference = _protocol_reference(experiments)
        contexts = [_redesign_context(attempts[-1], current)] if current["origin"] == "redesign" else []
        if reference is not None:
            contexts.append(_protocol_context(reference))
        design_context = "\n\n".join(contexts) or None
        design_result = _stage(report, f"{prefix}design", _design_and_validate_from_hypothesis,
                               topic, current["hypothesis"], max_revision_rounds, design_context)
        if design_result is None:
            print(f"Deelexperiment {i}: geen specificatie kunnen genereren.")
        else:
            _finalize(report, f"{prefix}design", rounds_needed=design_result["rounds_needed"],
                      fully_approved=design_result["fully_approved"], origin=current["origin"])
            spec = design_result["final_spec"]
            reference_code = None
            if reference is not None:
                spec["protocol_reference_experiment"] = reference["index"]
                reference_code = _successful_code(reference["exec_report"])
            if not design_result["fully_approved"]:
                print(f"WAARSCHUWING: specificatie voor deelexperiment {i} niet volledig goedgekeurd, "
                      f"wordt toch uitgevoerd.")

            exec_report, interpretation, quality_log = _run_execution_and_interpretation_with_quality_loop(
                report, topic, spec,
                allow_network=allow_network, max_quality_rounds=max_quality_rounds, stage_prefix=prefix,
                reference_code=reference_code,
            )
            if exec_report is None or interpretation is None:
                print(f"Deelexperiment {i}: geen bruikbaar uitvoerings-/interpretatieverslag.")
            else:
                gate_passed = _quality_gate_passed(interpretation)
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
                    "hypothesis_entry": current,
                    "spec": spec,
                    "exec_report": exec_report,
                    "interpretation": interpretation,
                    "quality_rounds_needed": quality_log[-1]["round"] if quality_log else 0,
                    "quality_log": quality_log,
                })

        attempts.append(summarize_attempt(i, current, exec_report, interpretation, gate_passed))
        if not remaining:
            break
        decision = _stage(report, f"research_director_after_{i}", decide_next_step, programme, attempts, remaining)
        if decision is None:  # de directeur-stage zelf crashte: veilig het plan volgen
            decision = {"decision": "next_planned", "rationale": "Directeur-stage mislukte; het plan wordt gevolgd.",
                        "fallback": True}
        decision = dict(decision, after_experiment=i)
        decisions.append(decision)
        _finalize(report, f"research_director_after_{i}", decision=decision["decision"])
        print(f"\nONDERZOEKSDIRECTEUR na experiment {i}: {decision['decision']} -- {decision.get('rationale', '')}")
        current = apply_decision(decision, current, i, remaining)

    report["experiments_succeeded"] = len(experiments)
    # "planned" = effectief gestarte experimenten: minder dan het maximum is sinds het adaptieve programma
    # een bewuste keuze van de directeur, geen mislukking (zie _determine_final_status()).
    report["experiments_planned"] = i
    report["experiments_max"] = len(planned)
    report["director_decisions"] = decisions
    programme["director_decisions"] = decisions
    programme["executed_hypotheses"] = [{"index": a["index"], "hypothesis": a["hypothesis"], "origin": a["origin"]}
                                        for a in attempts]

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
        info = report["stages"]["thesis_chapters"]
        if info.get("resumed") and info.get("md_path"):
            md_path, json_path, latex_zip_path = info["md_path"], info.get("json_path"), info.get("latex_zip_path")
        else:
            md_path, json_path, latex_zip_path = save_thesis_chapters(chapters)
        _finalize(report, "thesis_chapters", md_path=md_path, json_path=json_path,
                  latex_zip_path=latex_zip_path)

    # --- Deel 6: beoordeling — de LAATSTE agent van de architectuur (promotor-
    # feedback 8 september 2026), beoordeelt het gegenereerde document tegen de
    # officiële UGent-rubric (zie grading/rubric.py + grading/grade_thesis.py).
    if md_path is not None:
        grading = _stage(report, "thesis_grading", _grade_generated_thesis, topic, md_path)
        if grading is not None:
            grading_path = _save_once(report, "thesis_grading", lambda: save_grading_report(topic, grading))
            _finalize(report, "thesis_grading", path=grading_path)

            # --- Deel 7: eindpakket — thesis + beoordeling samengebundeld in één map ---
            package_dir = _stage(report, "final_package", _build_final_package,
                                  topic, md_path, grading, latex_zip_path)
            if package_dir is not None:
                _finalize(report, "final_package", path=package_dir)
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

def _git_info() -> tuple[str | None, bool | None]:
    import subprocess
    try:
        commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, timeout=15).stdout.strip() or None
        dirty = bool(subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True, timeout=30).stdout.strip())
        return commit, dirty
    except (OSError, subprocess.SubprocessError):
        return None, None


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
    # Kost over ALLE pipeline-stages, ook die uit een checkpoint kwamen (hun kost staat in de stage-info).
    report["cost_estimate"] = cost_report({n: i.get("cost_usd") for n, i in report["stages"].items()})
    # Reproduceerbaarheid: welke modellen/omgeving deze run gebruikte (LLM-aanroepen zelf zijn niet
    # deterministisch; de sandbox-pakketten per uitvoering staan in elk uitvoeringsrapport).
    report["reproducibility"] = {
        "models_per_stage": resolved_stage_models(),
        "git_commit": _git_info()[0], "git_dirty": _git_info()[1],
        "python": sys.version.split()[0],
    }
    if note:
        report["note"] = note
        print(f"\n{note}")

    path = save_pipeline_report(report)
    report["report_path"] = path
    print_pipeline_summary(report)
    if report.get("run_id") and not report["final_status"].startswith("compleet"):
        print(f"\nNiet compleet. Hervatten (geslaagde stages worden overgeslagen): "
              f"python run_pipeline.py --resume {report['run_id']}")
    return report


def save_pipeline_report(report: dict, folder: str = paths.RUNS) -> str:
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
    cost = report.get("cost_estimate") or {}
    if cost.get("total_usd"):
        print(f"Geschatte LLM-kost: ${cost['total_usd']:.2f} (~€{cost['total_eur']:.2f}; schatting, zie llm_providers.py)")
    if "experiments_planned" in report:
        print(f"Deelexperimenten geslaagd: {report['experiments_succeeded']}/{report['experiments_planned']}"
              + (f" (maximum {report['experiments_max']})" if report.get("experiments_max") else ""))
        for d in report.get("director_decisions") or []:
            print(f"  Directeur na experiment {d['after_experiment']}: {d['decision']}")
    print("\nPer stage:")
    for name, info in report["stages"].items():
        status = info.get("status", "?")
        duration = info.get("duration_seconds")
        extra = f" ({duration}s{_cost_suffix(info)})" if duration is not None else ""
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
    if "--resume" in args:
        i = args.index("--resume")
        rid = args[i + 1] if i + 1 < len(args) else None
        if not rid:
            sys.exit("Gebruik: python run_pipeline.py --resume <run_id>   (het run-id staat bij de start van elke run)")
        meta_path = os.path.join(CHECKPOINT_ROOT, rid, "_run.json")
        if not os.path.isfile(meta_path):
            sys.exit(f"Geen checkpoints gevonden voor run-id '{rid}' ({meta_path}). "
                     f"Beschikbaar: {sorted(os.listdir(CHECKPOINT_ROOT)) if os.path.isdir(CHECKPOINT_ROOT) else '(geen)'}")
        with open(meta_path, encoding="utf-8") as f:
            meta = json.load(f)
        run_full_pipeline(meta.pop("topic"), resume_run_id=rid, **meta)
        sys.exit(0)
    skip_literature = "--skip-literature" in args
    if skip_literature:
        args.remove("--skip-literature")
    max_experiments = 3
    if "--max-experiments" in args:  # bv. 2 voor een goedkopere validatierun (28 okt 2026)
        i = args.index("--max-experiments")
        max_experiments = int(args[i + 1])
        del args[i:i + 2]
    topic = args[0] if args else "graph coloring algorithm optimization"
    run_full_pipeline(topic, skip_literature=skip_literature, max_experiments=max_experiments)
