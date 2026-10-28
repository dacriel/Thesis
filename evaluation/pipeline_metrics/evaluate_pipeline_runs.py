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

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from topics import all_topic_subfields, EVALUATION_TOPICS  # noqa: E402
from run_data import resolve, load_json, experiment_rounds  # noqa: E402
from convergence import convergence_summary  # noqa: E402

TOPIC_SUBFIELDS = all_topic_subfields()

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
# de al bestaande, gelogde outputs/runs/*.json-verslagen (en de bijhorende
# outputs/grading/*.json waar aanwezig) -- geen enkel cijfer wordt door een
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
    if any(k.startswith("research_director_after_") for k in stages):
        return "adaptive"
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
                "gate_passed": val.get("quality_gate_passed"),   # sinds 29 okt 2026 vastgelegd per ronde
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
        first_round = rounds[0] if rounds else None
        def _passed(r):
            if r and r.get("gate_passed") is not None:
                return bool(r["gate_passed"])
            return bool(r and r["fidelity"] == "volledig" and r["verdict"] not in ("niet_conclusief", None))
        gate_passed = _passed(final_round)
        # Zelfde poort-criterium, maar toegepast op de EERSTE poging -- dit is
        # de correcte vergelijkingsbasis om te meten of de kwaliteitslus echt
        # iets redt ("zonder de lus" vs. "met de lus"). 'quality_rounds_needed
        # == 0' is GEEN geldige stand-in daarvoor: dat zegt enkel dat de lus
        # vroeg stopte, niet noodzakelijk omdat de poort toen al gehaald was.
        first_round_gate_passed = _passed(first_round)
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
            "first_round_gate_passed": first_round_gate_passed if rounds else None,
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
    if grading_stage and resolve(grading_stage.get("path")):
        with open(resolve(grading_stage["path"]), encoding="utf-8") as f:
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
    design_approved = [e["design_fully_approved"] for e in experiments if e["design_fully_approved"] is not None]
    verdicts = [e["final_verdict"] for e in experiments if e["final_verdict"]]

    return {
        "topic": report.get("topic"),
        "subfield": TOPIC_SUBFIELDS.get(report.get("topic"), "onbekend"),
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
        "quality_first_try_rate": (
            sum(1 for r in quality_rounds if r == 0) / len(quality_rounds) if quality_rounds else None
        ),
        "quality_gate_pass_rate": (sum(gates_passed) / len(gates_passed)) if gates_passed else None,
        "design_eventual_approval_rate": (
            sum(1 for a in design_approved if a) / len(design_approved) if design_approved else None
        ),
        "verdict_distribution": {v: verdicts.count(v) for v in set(verdicts)},
        "grading": grading_summary,
        # Tijd/tokens per LLM-aanroep-stage (evaluatiepunt A) -- pas beschikbaar
        # voor runs sinds de llm_providers.py-instrumentatie (22 sep); oudere
        # verslagen hebben dit veld niet, expliciet None i.p.v. stil weggelaten.
        "stage_usage": report.get("stage_usage"),
        **_e5_run_fields(report),
    }


# ---------------------------------------------------------
# E5 -- proces, kost en tijd (28 okt 2026; zie het evaluatieplan)
# ---------------------------------------------------------

E5_THRESHOLDS = {"min_complete_share": 7 / 8, "max_median_cost_eur": 10.0, "max_median_hours": 12.0}


def _failure_cause(stages: dict) -> str | None:
    for name, info in stages.items():
        if isinstance(info, dict) and info.get("status") == "mislukt":
            return f"{name}: {str(info.get('error'))[:200]}"
    return None


def _completion(report: dict) -> str:
    """complete = beoordeelde thesis; partial = thesis zonder (geslaagde) beoordeling; failed = geen thesis."""
    stages = report.get("stages", {})
    if (stages.get("thesis_grading") or {}).get("status") == "ok":
        return "complete"
    if (stages.get("thesis_chapters") or {}).get("status") == "ok":
        return "partial"
    return "failed"


def _e5_run_fields(report: dict) -> dict:
    stages = report.get("stages", {})
    # Wandkloktijd = som van de stageduren: een hervatte run heeft een korte total_duration_seconds (enkel het
    # hervatte deel), maar de stages uit de checkpoints behouden hun oorspronkelijke duur.
    stage_seconds = round(sum((i.get("duration_seconds") or 0) for i in stages.values() if isinstance(i, dict)), 1)
    cost = report.get("cost_estimate") or {}
    undertrained = []
    for idx, rounds in experiment_rounds(report).items():
        final = rounds[-1] if rounds else {}
        if final.get("exec_path"):
            out = load_json(final["exec_path"]).get("final_output")
            if isinstance(out, dict) and any(r["undertrained"] for r in convergence_summary(out)):
                undertrained.append(idx)
    decisions = [d.get("decision") for d in report.get("director_decisions") or []]
    return {
        "run_id": report.get("run_id"),
        "started_at": report.get("started_at"),
        "git_commit": (report.get("reproducibility") or {}).get("git_commit"),
        "completion": _completion(report),
        "failure_cause": _failure_cause(stages),
        "wall_clock_seconds": stage_seconds,
        "cost_eur": cost.get("total_eur"),
        "cost_per_stage_usd": cost.get("per_stage_usd"),
        "director_decisions": {d: decisions.count(d) for d in set(decisions)},
        "experiments_undertrained_final_round": undertrained,
        "resumed": any(isinstance(i, dict) and i.get("resumed") for i in stages.values()),
    }


def dedupe_resumed(per_run: list[dict]) -> list[dict]:
    """Een hervatting schrijft een nieuw verslag met hetzelfde run_id: enkel het laatste (volledigste) telt."""
    by_id, rest = {}, []
    for run in per_run:
        if run.get("run_id"):
            prev = by_id.get(run["run_id"])
            if prev is None or os.path.basename(run["_source"]) > os.path.basename(prev["_source"]):
                by_id[run["run_id"]] = run
        else:
            rest.append(run)
    return rest + list(by_id.values())


def e5_summary(per_run: list[dict]) -> dict:
    n = len(per_run)
    completions = [r["completion"] for r in per_run]
    costs = [r["cost_eur"] for r in per_run if r["cost_eur"] is not None]
    hours = [r["wall_clock_seconds"] / 3600 for r in per_run if r["wall_clock_seconds"]]
    complete_share = completions.count("complete") / n if n else None
    median_cost = statistics.median(costs) if costs else None
    median_hours = statistics.median(hours) if hours else None
    stage_costs: dict[str, list[float]] = {}
    for r in per_run:
        for st, c in (r["cost_per_stage_usd"] or {}).items():
            stage_costs.setdefault(re.sub(r"^experiment_\d+_", "experiment_*_", st), []).append(c)
    return {
        "n_runs": n,
        "completion_counts": {c: completions.count(c) for c in ("complete", "partial", "failed")},
        "failure_causes": [{"topic": r["topic"], "completion": r["completion"], "cause": r["failure_cause"]}
                           for r in per_run if r["completion"] != "complete"],
        "cost_eur": {"median": median_cost, "min": min(costs) if costs else None, "max": max(costs) if costs else None,
                     "runs_with_cost": len(costs)},
        "wall_clock_hours": {"median": round(median_hours, 2) if median_hours else None,
                             "min": round(min(hours), 2) if hours else None, "max": round(max(hours), 2) if hours else None},
        "mean_cost_usd_per_stage_type": {k: round(statistics.mean(v), 4) for k, v in sorted(stage_costs.items())},
        "git_commits": sorted({r["git_commit"] for r in per_run if r.get("git_commit")}),
        "pass": {
            "complete_share": complete_share is not None and complete_share >= E5_THRESHOLDS["min_complete_share"],
            "median_cost": median_cost is not None and median_cost <= E5_THRESHOLDS["max_median_cost_eur"],
            "median_wall_clock": median_hours is not None and median_hours <= E5_THRESHOLDS["max_median_hours"],
        },
    }


def evaluate_all_runs(folder: str = os.path.join("outputs", "runs"), since: str | None = None,
                      evaluation_topics: bool = False) -> dict:
    """Evalueert ELK pipeline-verslag in 'folder' apart, en telt daarna samen op
    tot geaggregeerde statistieken over alle runs heen -- dit is de "start
    evaluating steps"-vraag concreet ingevuld: hoe functioneert elke stap van
    de pipeline, over meerdere runs/onderwerpen heen, niet enkel of het
    EINDDOCUMENT van 1 run er goed uitzag."""
    paths = sorted(glob.glob(os.path.join(folder, "*.json")))
    per_run = [evaluate_run(json.load(open(p, encoding="utf-8"))) | {"_source": p} for p in paths]
    per_run = dedupe_resumed(per_run)
    if since:
        per_run = [r for r in per_run if (r.get("started_at") or "") >= since]
    if evaluation_topics:
        wanted = {t.lower() for t, _ in EVALUATION_TOPICS}
        per_run = [r for r in per_run if (r["topic"] or "").lower() in wanted]

    all_experiments = [e for run in per_run for e in run["experiments"]]
    design_rounds = [e["design_rounds_needed"] for e in all_experiments if e["design_rounds_needed"] is not None]
    quality_rounds = [e["quality_rounds_needed"] for e in all_experiments if e["quality_rounds_needed"] is not None]
    gates_passed = [e["quality_gate_passed"] for e in all_experiments if e["quality_gate_passed"] is not None]
    first_round_gates_passed = [e["first_round_gate_passed"] for e in all_experiments if e["first_round_gate_passed"] is not None]
    design_approved = [e["design_fully_approved"] for e in all_experiments if e["design_fully_approved"] is not None]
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

    # -- Innovatieve toevoeging 1: kost/tijd-bottleneck per stage, over alle
    # runs heen (enkel runs mét de instrumentatie, sinds 22 sep) --
    stage_usage_totals: dict[str, dict] = {}
    for run in per_run:
        if not run["stage_usage"]:
            continue
        for stage, s in run["stage_usage"].items():
            acc = stage_usage_totals.setdefault(stage, {
                "n_calls": 0, "total_duration_sec": 0.0, "total_tokens": 0, "n_runs": 0,
            })
            acc["n_calls"] += s["n_calls"]
            acc["total_duration_sec"] += s["total_duration_sec"]
            acc["total_tokens"] += s["total_tokens"]
            acc["n_runs"] += 1
    for stage, acc in stage_usage_totals.items():
        acc["total_duration_sec"] = round(acc["total_duration_sec"], 1)
        acc["avg_duration_sec_per_run"] = round(acc["total_duration_sec"] / acc["n_runs"], 1)

    # -- Innovatieve toevoeging 2: "redt de lus echt iets" -- eerste-poging-
    # slaagkans vs. UITEINDELIJKE slaagkans, voor zowel de ontwerp- als de
    # kwaliteitslus. Groot verschil = de retry/revisie-mechanismen doen echt
    # werk; klein verschil = de lus kost vooral tijd zonder veel op te leveren.
    loop_value = {
        "design": {
            "first_try_rate": (sum(1 for r in design_rounds if r == 0) / len(design_rounds)) if design_rounds else None,
            "eventual_approval_rate": (sum(1 for a in design_approved if a) / len(design_approved)) if design_approved else None,
        },
        "quality": {
            "first_try_rate": (
                sum(1 for p in first_round_gates_passed if p) / len(first_round_gates_passed)
            ) if first_round_gates_passed else None,
            "eventual_pass_rate": (sum(gates_passed) / len(gates_passed)) if gates_passed else None,
        },
    }

    # -- Innovatieve toevoeging 3: per CS-subveld uitgesplitst -- generaliseert
    # de architectuur even goed over verschillende vakgebieden, of werkt ze
    # beter/slechter op bepaalde types onderwerpen? --
    subfield_breakdown = {}
    for run in per_run:
        sf = run["subfield"]
        b = subfield_breakdown.setdefault(sf, {"n_runs": 0, "statuses": [], "durations": [],
                                                 "design_first_try_rates": [], "quality_gate_pass_rates": []})
        b["n_runs"] += 1
        b["statuses"].append(run["final_status"])
        if run["total_duration_seconds"]:
            b["durations"].append(run["total_duration_seconds"])
        if run["design_first_try_rate"] is not None:
            b["design_first_try_rates"].append(run["design_first_try_rate"])
        if run["quality_gate_pass_rate"] is not None:
            b["quality_gate_pass_rates"].append(run["quality_gate_pass_rate"])
    for sf, b in subfield_breakdown.items():
        b["final_status_counts"] = {s: b["statuses"].count(s) for s in set(b["statuses"])}
        b["avg_duration_seconds"] = round(statistics.mean(b["durations"]), 1) if b["durations"] else None
        b["avg_design_first_try_rate"] = (
            round(statistics.mean(b["design_first_try_rates"]), 2) if b["design_first_try_rates"] else None
        )
        b["avg_quality_gate_pass_rate"] = (
            round(statistics.mean(b["quality_gate_pass_rates"]), 2) if b["quality_gate_pass_rates"] else None
        )
        del b["statuses"], b["durations"], b["design_first_try_rates"], b["quality_gate_pass_rates"]

    # -- Innovatieve toevoeging 4: breedte van het onderzoeksprogramma (1 vs.
    # meerdere gekozen deelhypotheses) vs. slaagkans -- kost de vrijheid om
    # zelf N te kiezen (zie formulate_research_programme.py) kwaliteit? --
    breadth_vs_quality = {}
    for run in per_run:
        if run["era"] != "programme" or not run["experiments"]:
            continue
        n = len(run["experiments"])
        bucket = "1_hypothese" if n == 1 else "2plus_hypotheses"
        b = breadth_vs_quality.setdefault(bucket, {"n_runs": 0, "design_first_try_rates": [], "quality_gate_pass_rates": []})
        b["n_runs"] += 1
        if run["design_first_try_rate"] is not None:
            b["design_first_try_rates"].append(run["design_first_try_rate"])
        if run["quality_gate_pass_rate"] is not None:
            b["quality_gate_pass_rates"].append(run["quality_gate_pass_rate"])
    for bucket, b in breadth_vs_quality.items():
        b["avg_design_first_try_rate"] = (
            round(statistics.mean(b["design_first_try_rates"]), 2) if b["design_first_try_rates"] else None
        )
        b["avg_quality_gate_pass_rate"] = (
            round(statistics.mean(b["quality_gate_pass_rates"]), 2) if b["quality_gate_pass_rates"] else None
        )
        del b["design_first_try_rates"], b["quality_gate_pass_rates"]

    return {
        "generated_at": datetime.now().isoformat(),
        "num_runs_evaluated": len(per_run),
        "filters": {"since": since, "evaluation_topics": evaluation_topics},
        "runs": per_run,
        "e5": e5_summary(per_run),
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
            "stage_usage_totals": stage_usage_totals,
            "loop_value": loop_value,
            "subfield_breakdown": subfield_breakdown,
            "breadth_vs_quality": breadth_vs_quality,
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
        f"pipeline-run(s) in `outputs/runs/`. Elke metriek hieronder is een pure, mechanische "
        f"afleiding uit de al gelogde procesdata -- GEEN LLM-oordeel. Dit beoordeelt het "
        f"functioneren van de PIPELINE-STAPPEN zelf, los van hoe goed het einddocument van "
        f"1 specifieke run gegradeerd werd (zie daarvoor grading/grade_thesis.py).*",
        "",
        "## E5 -- proces, kost en tijd",
        "",
        f"- Runs: {evaluation['e5']['n_runs']} (filters: {evaluation['filters']}); voltooiing: "
        f"{evaluation['e5']['completion_counts']}",
        f"- Kost per run (EUR): {evaluation['e5']['cost_eur']}",
        f"- Wandkloktijd per run (uur, som van de stageduren): {evaluation['e5']['wall_clock_hours']}",
        f"- Drempels (>= 7/8 compleet, mediaan <= EUR 10 en <= 12 u): {evaluation['e5']['pass']}",
        *[f"- Niet compleet: {f['topic']} ({f['completion']}): {f['cause']}" for f in evaluation["e5"]["failure_causes"]],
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

    lv = agg["loop_value"]
    lines.append("")
    lines.append("## Doet de zelfcorrectie-lus (revisie/retry) echt iets?")
    lines.append("")
    lines.append(
        "Eerste-poging-slaagkans vs. uiteindelijke slaagkans, per lus -- een groot verschil "
        "toont dat de lus effectief experimenten redt die anders zouden falen; een klein "
        "verschil toont dat de lus vooral tijd kost zonder veel op te leveren."
    )
    lines.append("")
    if lv["design"]["first_try_rate"] is not None:
        lines.append(
            f"- **Ontwerp-lus**: {lv['design']['first_try_rate'] * 100:.0f}% eerste-poging-goedkeuring "
            f"-> {lv['design']['eventual_approval_rate'] * 100:.0f}% uiteindelijke goedkeuring "
            f"({(lv['design']['eventual_approval_rate'] - lv['design']['first_try_rate']) * 100:+.0f} procentpunt door revisie)."
        )
    if lv["quality"]["first_try_rate"] is not None:
        lines.append(
            f"- **Kwaliteitslus** (uitvoering+interpretatie): {lv['quality']['first_try_rate'] * 100:.0f}% "
            f"eerste-poging-goedkeuring -> {lv['quality']['eventual_pass_rate'] * 100:.0f}% uiteindelijke poort-slaagkans "
            f"({(lv['quality']['eventual_pass_rate'] - lv['quality']['first_try_rate']) * 100:+.0f} procentpunt door retries)."
        )

    if agg["stage_usage_totals"]:
        lines.append("")
        lines.append("## Tijd-/tokenverbruik per pipeline-stap (bottleneck-analyse)")
        lines.append("")
        lines.append("| Stap | Aanroepen | Totale tijd (s) | Gem. tijd/run (s) | Totale tokens |")
        lines.append("|---|---:|---:|---:|---:|")
        for stage, s in sorted(agg["stage_usage_totals"].items(), key=lambda kv: -kv[1]["total_duration_sec"]):
            lines.append(
                f"| {stage} | {s['n_calls']} | {s['total_duration_sec']:.0f} | "
                f"{s['avg_duration_sec_per_run']:.0f} | {s['total_tokens']} |"
            )
        lines.append("")
        lines.append("*(Enkel runs sinds de llm_providers.py-instrumentatie van 22 september bevatten dit; "
                      "oudere runs ontbreken hier maar tellen wel mee in de andere metrieken hierboven.)*")

    if agg["subfield_breakdown"]:
        lines.append("")
        lines.append("## Per CS-subveld")
        lines.append("")
        lines.append("Generaliseert de architectuur even goed over verschillende vakgebieden?")
        lines.append("")
        lines.append("| Subveld | # runs | Eindstatus | Gem. duur (s) | Ontwerp 1e-poging | Kwaliteitspoort gehaald |")
        lines.append("|---|---:|---|---:|---:|---:|")
        for sf, b in sorted(agg["subfield_breakdown"].items()):
            dft = f"{b['avg_design_first_try_rate'] * 100:.0f}%" if b["avg_design_first_try_rate"] is not None else "n.v.t."
            qgp = f"{b['avg_quality_gate_pass_rate'] * 100:.0f}%" if b["avg_quality_gate_pass_rate"] is not None else "n.v.t."
            dur = f"{b['avg_duration_seconds']:.0f}" if b["avg_duration_seconds"] is not None else "n.v.t."
            lines.append(f"| {sf} | {b['n_runs']} | {b['final_status_counts']} | {dur} | {dft} | {qgp} |")

    if agg["breadth_vs_quality"]:
        lines.append("")
        lines.append("## Kost de vrijheid om zelf het aantal deelhypotheses te kiezen kwaliteit?")
        lines.append("")
        lines.append("(1 deelhypothese vs. 2+ -- zie `research_design/formulate_research_programme.py`)")
        lines.append("")
        for bucket, b in sorted(agg["breadth_vs_quality"].items()):
            dft = f"{b['avg_design_first_try_rate'] * 100:.0f}%" if b["avg_design_first_try_rate"] is not None else "n.v.t."
            qgp = f"{b['avg_quality_gate_pass_rate'] * 100:.0f}%" if b["avg_quality_gate_pass_rate"] is not None else "n.v.t."
            lines.append(f"- **{bucket}** ({b['n_runs']} runs): ontwerp 1e-poging {dft}, kwaliteitspoort gehaald {qgp}")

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


def save_evaluation(evaluation: dict, folder: str = "evaluation/pipeline_metrics/output") -> tuple[str, str]:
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
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", help="enkel runs gestart vanaf deze datum (ISO), bv. de dag van architecture-v1")
    ap.add_argument("--evaluation-topics", action="store_true", help="enkel de acht evaluatieonderwerpen (topics.EVALUATION_TOPICS)")
    args = ap.parse_args()
    evaluation = evaluate_all_runs(since=args.since, evaluation_topics=args.evaluation_topics)
    md_path, json_path = save_evaluation(evaluation)
    print("\n" + render_evaluation_markdown(evaluation))
