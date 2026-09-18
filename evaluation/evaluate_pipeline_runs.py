import os
import re
import sys
import json
import glob
import statistics
from datetime import datetime

# Zie interpretation/interpret_results.py voor waarom dit nodig is: de Windows-
# console-encoding kan anders crashen op bepaalde Unicode-tekens.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# ---------------------------------------------------------
# Procesevaluatie over de pipeline-runs zelf (nieuw, 18 september 2026).
# ---------------------------------------------------------
# Aanleiding, letterlijk uit de promotor-notities: "Does the rubric equally
# apply to all the steps?" -- verduidelijkt door de student: de bestaande
# beoordeling (grading/grade_thesis.py) kijkt ENKEL naar het EINDDOCUMENT; de
# afzonderlijke stappen van de pipeline zelf (literatuurstudie, onderzoeks-
# programma, ontwerp, uitvoering+kwaliteitslus, beoordeling) worden nergens
# apart op hun EIGEN functioneren gecheckt. Dit is bewust een APARTE,
# aanvullende evaluatie -- GEEN uitbreiding van de officiële UGent-rubric zelf
# (die blijft letterlijk, ongewijzigd, voor het beoordelen van het document,
# zie grading/rubric.py) -- want deze evaluatie beoordeelt het AI-SYSTEEM,
# niet een student.
#
# GEEN LLM-stap: elke metriek hieronder is een PUUR MECHANISCHE afleiding uit
# de al bestaande, gelogde pipeline_runs/*.json-verslagen (en de bijhorende
# grading/output/*.json waar aanwezig) -- geen enkel cijfer wordt door een
# taalmodel "beoordeeld" of verzonnen. Dat is bewust: dit moet een objectieve,
# reproduceerbare systeemevaluatie zijn, geen tweede laag AI-oordeel.
#
# Werkt op ELK bestaand pipeline-verslag, ongeacht welke architectuurversie
# het produceerde (zie _detect_era()) -- de oudste verslagen (31 augustus) en
# de tussenversie (8 september, vóór het onderzoeksprogramma) hebben een
# platte structuur zonder 'experiment_<i>_'-voorvoegsel en zonder aparte
# quality_loop-stage; die worden zo goed mogelijk mee opgenomen, met expliciet
# "n.v.t. voor deze architectuurversie" waar een metriek niet afleidbaar is --
# nooit stilzwijgend overgeslagen of ingevuld met een gok.

FIDELITY_RANK = {"n.v.t._mislukt": 0, "sterk_vereenvoudigd": 1, "gedeeltelijk": 2, "volledig": 3}
CONCLUSIVE_VERDICTS = {"bevestigd", "verworpen", "gedeeltelijk_bevestigd"}

_DESIGN_STAGE_RE = re.compile(r"^experiment(?:_(\d+))?_design$")
_INTERP_STAGE_RE = re.compile(r"^experiment(?:_(\d+))?_interpretation(?:_kwaliteitsronde(\d+))?$")
_QUALITY_LOOP_STAGE_RE = re.compile(r"^experiment(?:_(\d+))?_quality_loop$")


def _detect_era(stages: dict) -> str:
    """'programme' (sinds 8-9 sep, onderzoeksprogramma met 1..N deelhypotheses),
    'quality_loop' (8 sep, vóór het onderzoeksprogramma: kwaliteitslus + grading,
    maar 1 vast experiment), 'legacy' (31 aug, geen kwaliteitslus, geen grading),
    of 'incomplete' (de run strandde vóór er ook maar 1 experiment-stage bereikt
    werd, bv. door een API-fout tijdens de literatuurstudie -- geen architectuur-
    versie af te leiden, dus niet meetellen bij de per-stap-metrieken)."""
    if any(k.startswith("experiment_") and k[len("experiment_"):len("experiment_") + 1].isdigit() for k in stages):
        return "programme"
    if "thesis_grading" in stages or any("kwaliteitsronde" in k for k in stages):
        return "quality_loop"
    if "experiment_design" in stages or (stages.get("research_programme", {}).get("status") == "ok"):
        return "legacy"
    return "incomplete"


def _extract_experiments(stages: dict) -> list[dict]:
    """Groepeert alle experiment_(<i>_)?design / interpretation(_kwaliteitsrondeN)
    stages tot een lijst van genormaliseerde deelexperiment-samenvattingen --
    werkt op zowel de platte (Era A/B) als voorvoegsel-structuur (Era C)."""
    design_by_idx = {}
    for key, val in stages.items():
        m = _DESIGN_STAGE_RE.match(key)
        if m:
            idx = int(m.group(1)) if m.group(1) else 1
            design_by_idx[idx] = val

    rounds_by_idx = {}
    for key, val in stages.items():
        m = _INTERP_STAGE_RE.match(key)
        if m:
            idx = int(m.group(1)) if m.group(1) else 1
            round_num = int(m.group(2)) if m.group(2) else 0
            rounds_by_idx.setdefault(idx, []).append({
                "round": round_num,
                "fidelity": val.get("fidelity"),
                "verdict": val.get("hypothesis_verdict"),
            })

    quality_loop_by_idx = {}
    for key, val in stages.items():
        m = _QUALITY_LOOP_STAGE_RE.match(key)
        if m:
            idx = int(m.group(1)) if m.group(1) else 1
            quality_loop_by_idx[idx] = val

    all_idx = sorted(set(design_by_idx) | set(rounds_by_idx))
    experiments = []
    for idx in all_idx:
        rounds = sorted(rounds_by_idx.get(idx, []), key=lambda r: r["round"])
        design = design_by_idx.get(idx)
        quality_loop_stage = quality_loop_by_idx.get(idx)

        final_round = rounds[-1] if rounds else None
        gate_passed = bool(
            final_round and final_round["fidelity"] == "volledig"
            and final_round["verdict"] not in ("niet_conclusief", None)
        )
        # "beste ronde ipv laatste"-override (zie run_pipeline.py, _quality_rank())
        # is enkel detecteerbaar via de expliciete 'note' in de Era-C quality_log --
        # voor oudere verslagen (die de fix nog niet hadden) is dit niet af te leiden.
        override_used = None
        if quality_loop_stage and quality_loop_stage.get("quality_log"):
            override_used = any("note" in r for r in quality_loop_stage["quality_log"])

        experiments.append({
            "index": idx,
            "hypothesis": (design or {}).get("hypothesis"),
            "design_rounds_needed": (design or {}).get("rounds_needed"),
            "design_fully_approved": (design or {}).get("fully_approved"),
            "quality_rounds_needed": (len(rounds) - 1) if rounds else None,
            "final_fidelity": final_round["fidelity"] if final_round else None,
            "final_verdict": final_round["verdict"] if final_round else None,
            "quality_gate_passed": gate_passed if rounds else None,
            "best_round_override_used": override_used,
        })
    return experiments


def evaluate_run(report: dict) -> dict:
    """Bouwt de procesevaluatie voor ÉÉN pipeline-run, puur uit al gelogde,
    objectieve gegevens (geen LLM-oordeel)."""
    stages = report.get("stages", {})
    era = _detect_era(stages)
    experiments = _extract_experiments(stages)

    lit_outline = stages.get("literature_outline", {})
    lit_papers = stages.get("literature_papers", {})
    lit_chapter = stages.get("literature_chapter", {})
    literature = {
        "outline_ok": lit_outline.get("status") == "ok",
        "num_subsections": lit_outline.get("num_subsections"),
        "papers_stage_ok": lit_papers.get("status") == "ok",
        "chapter_ok": lit_chapter.get("status") == "ok",
        "duration_seconds": round(
            (lit_outline.get("duration_seconds") or 0)
            + (lit_papers.get("duration_seconds") or 0)
            + (lit_chapter.get("duration_seconds") or 0), 2
        ),
    }

    programme_stage = stages.get("research_programme")
    programme = None
    if programme_stage is not None:
        programme = {
            "ok": programme_stage.get("status") == "ok",
            "overarching_question": programme_stage.get("overarching_question"),
            "duration_seconds": programme_stage.get("duration_seconds"),
        }

    grading_summary = None
    grading_stage = stages.get("thesis_grading")
    if grading_stage and grading_stage.get("path") and os.path.isfile(grading_stage["path"]):
        with open(grading_stage["path"], encoding="utf-8") as f:
            grading_data = json.load(f)["grading"]
        levels = [entry["level"] for entry in grading_data.get("applicable_criteria", {}).values()]
        grading_summary = {
            "level_counts": {lvl: levels.count(lvl) for lvl in set(levels)},
            "num_criteria": len(levels),
            "critique_pass_made_changes": bool(grading_data.get("revision_notes")),
            "num_notable_gaps": len(grading_data.get("notable_gaps") or []),
        }

    design_rounds = [e["design_rounds_needed"] for e in experiments if e["design_rounds_needed"] is not None]
    quality_rounds = [e["quality_rounds_needed"] for e in experiments if e["quality_rounds_needed"] is not None]
    gates_passed = [e["quality_gate_passed"] for e in experiments if e["quality_gate_passed"] is not None]
    verdicts = [e["final_verdict"] for e in experiments if e["final_verdict"]]

    return {
        "topic": report.get("topic"),
        "era": era,
        "final_status": report.get("final_status"),
        "total_duration_seconds": report.get("total_duration_seconds"),
        "experiments_planned": report.get("experiments_planned", len(experiments) or None),
        "experiments_succeeded": report.get("experiments_succeeded"),
        "literature": literature,
        "research_programme": programme,
        "experiments": experiments,
        "design_first_try_rate": (
            sum(1 for r in design_rounds if r == 0) / len(design_rounds) if design_rounds else None
        ),
        "avg_design_rounds": statistics.mean(design_rounds) if design_rounds else None,
        "avg_quality_rounds": statistics.mean(quality_rounds) if quality_rounds else None,
        "quality_gate_pass_rate": (sum(gates_passed) / len(gates_passed)) if gates_passed else None,
        "verdict_distribution": {v: verdicts.count(v) for v in set(verdicts)},
        "grading": grading_summary,
    }


def evaluate_all_runs(folder: str = "pipeline_runs") -> dict:
    """Evalueert ELK pipeline-verslag in 'folder' apart, en telt daarna samen op
    tot geaggregeerde statistieken over alle runs heen -- dit is de "start
    evaluating steps"-vraag concreet ingevuld: hoe functioneert elke stap van
    de pipeline, over meerdere runs/onderwerpen heen, niet enkel of het
    EINDDOCUMENT van 1 run er goed uitzag."""
    paths = sorted(glob.glob(os.path.join(folder, "*.json")))
    per_run = [evaluate_run(json.load(open(p, encoding="utf-8"))) | {"_source": p} for p in paths]

    all_experiments = [e for run in per_run for e in run["experiments"]]
    design_rounds = [e["design_rounds_needed"] for e in all_experiments if e["design_rounds_needed"] is not None]
    quality_rounds = [e["quality_rounds_needed"] for e in all_experiments if e["quality_rounds_needed"] is not None]
    gates_passed = [e["quality_gate_passed"] for e in all_experiments if e["quality_gate_passed"] is not None]
    overrides = [e["best_round_override_used"] for e in all_experiments if e["best_round_override_used"] is not None]
    verdicts = [e["final_verdict"] for e in all_experiments if e["final_verdict"]]
    n_chosen = [run["research_programme"] is not None and len(run["experiments"]) or None for run in per_run
                if run["era"] == "programme"]
    n_chosen = [n for n in n_chosen if n]

    durations = [run["total_duration_seconds"] for run in per_run if run["total_duration_seconds"]]
    statuses = [run["final_status"] for run in per_run]

    all_level_counts = {}
    for run in per_run:
        if run["grading"]:
            for lvl, count in run["grading"]["level_counts"].items():
                all_level_counts[lvl] = all_level_counts.get(lvl, 0) + count

    return {
        "generated_at": datetime.now().isoformat(),
        "num_runs_evaluated": len(per_run),
        "runs": per_run,
        "aggregate": {
            "final_status_counts": {s: statuses.count(s) for s in set(statuses)},
            "duration_seconds": {
                "mean": statistics.mean(durations) if durations else None,
                "median": statistics.median(durations) if durations else None,
                "min": min(durations) if durations else None,
                "max": max(durations) if durations else None,
            },
            "num_experiments_evaluated": len(all_experiments),
            "avg_experiments_chosen_per_programme_run": statistics.mean(n_chosen) if n_chosen else None,
            "design_first_try_rate": (
                sum(1 for r in design_rounds if r == 0) / len(design_rounds) if design_rounds else None
            ),
            "avg_design_rounds": statistics.mean(design_rounds) if design_rounds else None,
            "avg_quality_rounds": statistics.mean(quality_rounds) if quality_rounds else None,
            "quality_gate_pass_rate": (sum(gates_passed) / len(gates_passed)) if gates_passed else None,
            "best_round_override_rate": (sum(overrides) / len(overrides)) if overrides else None,
            "verdict_distribution": {v: verdicts.count(v) for v in set(verdicts)},
            "grading_level_distribution": all_level_counts,
        },
    }


# ---------------------------------------------------------
# Leesbare Markdown-weergave
# ---------------------------------------------------------

def render_evaluation_markdown(evaluation: dict) -> str:
    agg = evaluation["aggregate"]
    lines = [
        "# Procesevaluatie van de pipeline zelf",
        "",
        f"*Gegenereerd op {evaluation['generated_at']} uit {evaluation['num_runs_evaluated']} "
        f"pipeline-run(s) in `pipeline_runs/`. Elke metriek hieronder is een pure, mechanische "
        f"afleiding uit de al gelogde procesdata -- GEEN LLM-oordeel. Dit beoordeelt het "
        f"functioneren van de PIPELINE-STAPPEN zelf, los van hoe goed het einddocument van "
        f"1 specifieke run gegradeerd werd (zie daarvoor grading/grade_thesis.py).*",
        "",
        "## Samenvatting over alle runs heen",
        "",
        f"- Eindstatus-verdeling: {agg['final_status_counts']}",
        f"- Totale duur per run (s): gemiddeld {agg['duration_seconds']['mean']:.0f}, "
        f"mediaan {agg['duration_seconds']['median']:.0f}, "
        f"min {agg['duration_seconds']['min']:.0f}, max {agg['duration_seconds']['max']:.0f}"
        if agg["duration_seconds"]["mean"] else "- Totale duur per run: (onbekend)",
        f"- Aantal deelexperimenten geëvalueerd: {agg['num_experiments_evaluated']}",
    ]
    if agg["avg_experiments_chosen_per_programme_run"] is not None:
        lines.append(
            f"- Gemiddeld aantal deelhypotheses dat het model zelf koos "
            f"(onderzoeksprogramma-architectuur): {agg['avg_experiments_chosen_per_programme_run']:.1f}"
        )
    if agg["design_first_try_rate"] is not None:
        lines.append(
            f"- Ontwerp in 1 keer goedgekeurd (geen revisieronde nodig): "
            f"{agg['design_first_try_rate'] * 100:.0f}% van de deelexperimenten "
            f"(gemiddeld {agg['avg_design_rounds']:.2f} revisierondes)"
        )
    if agg["avg_quality_rounds"] is not None:
        lines.append(f"- Gemiddeld aantal kwaliteitsrondes nodig (uitvoering+interpretatie): {agg['avg_quality_rounds']:.2f}")
    if agg["quality_gate_pass_rate"] is not None:
        lines.append(
            f"- Kwaliteitspoort effectief gehaald (i.p.v. na max. rondes toch de beste poging "
            f"gebruikt): {agg['quality_gate_pass_rate'] * 100:.0f}% van de deelexperimenten"
        )
    if agg["best_round_override_rate"] is not None:
        lines.append(
            f"- Bij de deelexperimenten waar dit detecteerbaar was (recentere architectuurversie): "
            f"de 'beste ronde i.p.v. laatste'-veiligheidsklep moest {agg['best_round_override_rate'] * 100:.0f}% "
            f"van de keer effectief ingrijpen -- bewijs dat die fix niet louter theoretisch is."
        )
    if agg["verdict_distribution"]:
        lines.append(f"- Verdeling hypothese-oordelen: {agg['verdict_distribution']} "
                      f"-- geen 100% 'bevestigd' is net een gezond teken (zie ook `interpretation/interpret_results.py`, p-hacking-preventie).")
    if agg["grading_level_distribution"]:
        lines.append(f"- Verdeling beoordelingsniveaus over alle gegradeerde runs heen: {agg['grading_level_distribution']}")

    lines.append("")
    lines.append("## Per run")
    for run in evaluation["runs"]:
        lines.append("")
        lines.append(f"### {run['topic']} ({run['era']}, {os.path.basename(run['_source'])})")
        lines.append(f"- Eindstatus: {run['final_status']} · duur: {run['total_duration_seconds']}s")
        if run["era"] == "incomplete":
            lines.append("  (gestrand vóór enige experiment-stage bereikt werd -- buiten scope van de per-stap-metrieken hierboven)")
            continue
        lines.append(
            f"- Literatuurstudie: outline {'ok' if run['literature']['outline_ok'] else 'MISLUKT'}, "
            f"{run['literature']['num_subsections']} subonderwerpen, "
            f"hoofdstuk {'ok' if run['literature']['chapter_ok'] else 'MISLUKT'} "
            f"({run['literature']['duration_seconds']}s)"
        )
        if run["research_programme"] and run["research_programme"]["overarching_question"]:
            lines.append(f"- Onderzoeksprogramma: \"{run['research_programme']['overarching_question']}\"")
        for exp in run["experiments"]:
            lines.append(
                f"  - Experiment {exp['index']}: ontwerp {exp['design_rounds_needed']} ronde(s) "
                f"(goedgekeurd: {exp['design_fully_approved']}), kwaliteitslus {exp['quality_rounds_needed']} "
                f"ronde(s), poort gehaald: {exp['quality_gate_passed']}, eindoordeel: {exp['final_verdict']} "
                f"({exp['final_fidelity']})"
                + (f" [beste-ronde-fix greep in]" if exp["best_round_override_used"] else "")
            )
        if run["grading"]:
            lines.append(
                f"- Beoordeling: {run['grading']['num_criteria']} criteria, "
                f"niveaus: {run['grading']['level_counts']}, "
                f"controle-pas paste iets aan: {run['grading']['critique_pass_made_changes']}, "
                f"{run['grading']['num_notable_gaps']} vermelde gaten"
            )

    return "\n".join(lines) + "\n"


def save_evaluation(evaluation: dict, folder: str = "evaluation/output") -> tuple[str, str]:
    os.makedirs(folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    md_path = f"{folder}/pipeline_process_evaluation_{timestamp}.md"
    json_path = f"{folder}/pipeline_process_evaluation_{timestamp}.json"

    with open(md_path, "w", encoding="utf-8") as f:
        f.write(render_evaluation_markdown(evaluation))
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(evaluation, f, indent=2, ensure_ascii=False)

    print(f"Procesevaluatie opgeslagen in: {md_path}")
    print(f"Volledige data opgeslagen in: {json_path}")
    return md_path, json_path


if __name__ == "__main__":
    evaluation = evaluate_all_runs()
    md_path, json_path = save_evaluation(evaluation)
    print("\n" + render_evaluation_markdown(evaluation))
