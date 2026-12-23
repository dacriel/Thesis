"""Dry run van de VOLLEDIGE pipeline zonder API-kost (27 okt 2026).

    python dry_run/run_dry_run.py [--experiments 3] [--keep]

Wat echt draait: run_pipeline.py met alle stages vanaf het onderzoeksprogramma (programma, ontwerp + validatie,
adaptieve directeur, agent-lus met de ECHTE Docker-sandbox, rechter + kwaliteitslus, convergentiecontrole,
gedeeld protocol, gestructureerd schrijven met controles, LaTeX, beoordeling, eindpakket) en daarna een
hervatting vanuit de checkpoints. Wat nep is: elk LLM-antwoord (dry_run/fake_llm.py), dat wel het verwachte
formaat volgt en net als de echte API weigert wat niet in het contextvenster past. De literatuurstudie wordt
niet opnieuw gezocht: het bewaarde hoofdstuk + bewijstabel in dry_run/input/ worden in de werkmap gekopieerd.

Alles gebeurt in een aparte werkmap (dry_run/ws/<tijdstempel>), zodat er geen nep-output in de
echte outputs/-map belandt. Vereist: Docker Desktop draait en de image research-sandbox bestaat."""
import argparse
import glob
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)
import paths  # noqa: E402
TOPIC = ("Data augmentation strategies for improving neural network generalization on image classification "
         "with limited training data")


def _docker_ready() -> str | None:
    try:
        r = subprocess.run(["docker", "image", "inspect", "research-sandbox"], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.SubprocessError) as e:
        return f"docker niet bereikbaar ({e})"
    return None if r.returncode == 0 else "Docker draait niet of de image research-sandbox ontbreekt (start Docker Desktop)"


def _prepare_workspace(keep_name: str) -> str:
    # Kort pad: Windows staat standaard geen paden > 260 tekens toe, en de pipeline gebruikt het volledige
    # onderwerp in bestandsnamen (het LaTeX-logo-pad is in de repo zelf al ~223 tekens).
    ws = os.path.join(ROOT, "dry_run", "ws", keep_name)
    os.makedirs(os.path.join(ws, paths.CHAPTERS), exist_ok=True)
    safe = TOPIC.replace(" ", "_").replace("/", "_")
    chapters = sorted(glob.glob(os.path.join(ROOT, "dry_run", "input", f"{safe}_*.md")), key=os.path.getmtime)
    if not chapters:
        raise SystemExit(f"Geen literatuurhoofdstuk voor '{TOPIC}' in dry_run/input/ -- nodig voor de dry run.")
    chapter = chapters[-1]
    shutil.copy2(chapter, os.path.join(ws, paths.CHAPTERS))
    evidence = chapter[:-3] + "_evidence.json"
    if os.path.isfile(evidence):
        shutil.copy2(evidence, os.path.join(ws, paths.CHAPTERS))
    return ws


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--experiments", type=int, default=3)
    ap.add_argument("--keep", action="store_true", help="werkmap na afloop niet verwijderen")
    args = ap.parse_args()

    problem = _docker_ready()
    if problem:
        raise SystemExit(f"Dry run kan niet starten: {problem}.")

    os.environ["PIPELINE_DRY_RUN"] = "1"
    ws = _prepare_workspace(datetime.now().strftime("%Y%m%d_%H%M%S"))
    sys.path.insert(0, ROOT)
    os.chdir(ws)
    print(f"Dry run in werkmap: {ws}\n")

    import run_pipeline as rp
    from dry_run import fake_llm

    report = rp.run_full_pipeline(TOPIC, skip_literature=True, max_experiments=args.experiments)
    calls_after_run = len(fake_llm.CALLS)

    # Hervatten: alles moet uit de checkpoints komen, zonder één nieuwe LLM-aanroep.
    resumed = rp.run_full_pipeline(TOPIC, skip_literature=True, max_experiments=args.experiments,
                                   resume_run_id=report["run_id"])

    checks = []
    def check(name, cond, extra=""):
        checks.append((name, bool(cond), extra))

    stages = report["stages"]
    failed = {n: i.get("error") for n, i in stages.items() if i.get("status") == "mislukt"}
    check("eindstatus compleet", str(report.get("final_status", "")).startswith("compleet"), report.get("final_status"))
    check("geen mislukte stages", not failed, failed)
    check(f"{args.experiments} experimenten geslaagd", report.get("experiments_succeeded") == args.experiments,
          report.get("experiments_succeeded"))
    decisions = [d["decision"] for d in report.get("director_decisions") or []]
    check("directeur: eerst 'adapted'", decisions[:1] == ["adapted"] or args.experiments < 2, decisions)
    if args.experiments >= 2:
        q2 = stages.get("experiment_2_quality_loop", {})
        check("kwaliteitslus: experiment 2 had een extra ronde", q2.get("rounds_needed") == 1, q2.get("rounds_needed"))
    stats = fake_llm.AGENT_STATS
    check("agent kreeg de convergentiefeedback in elke sessie",
          stats["agent_sessions"] > 0 and stats["convergence_feedback_seen"] == stats["agent_sessions"], stats)

    exec_paths = [i["path"] for n, i in stages.items() if n.startswith("experiment_") and "_execution" in n and i.get("path")]
    refs = []
    for p in exec_paths:
        with open(p, encoding="utf-8") as f:
            er = json.load(f)
        refs.append(er["spec"].get("protocol_reference_experiment"))
        tc = (er.get("final_output") or {}).get("training_convergence")
        check(f"eindrun in {os.path.basename(p)[-20:]} is geconvergeerd",
              tc and all(max(v["best_epochs"]) < 26 for v in tc.values()), tc)
    check("gedeeld protocol: latere experimenten verwijzen naar een referentie", any(r for r in refs[1:]), refs)

    chapters_info = stages.get("thesis_chapters", {})
    json_path = chapters_info.get("json_path")
    if json_path and os.path.isfile(json_path):
        with open(json_path, encoding="utf-8") as f:
            th = json.load(f)
        check("gestructureerd geschreven", th.get("writing_mode") == "structured", th.get("writing_mode"))
        removed = [len(s.get("removed_facts") or []) for s in th.get("fact_sheets") or []]
        check("verzonnen getal uit elke feitenfiche verwijderd", removed and all(n >= 1 for n in removed), removed)
        dropped = (th.get("discussion_preparation") or {}).get("dropped_links") or []
        check("niet-bestaande citatie uit de literatuurkoppelingen gevallen", len(dropped) >= 1, dropped)
        wc = th.get("writing_checks") or {}
        check("herstellus werd gebruikt", (wc.get("repair_rounds_total") or 0) >= 1, wc.get("repair_rounds_total"))
    else:
        check("thesis-JSON aanwezig", False, json_path)
    check("beoordeling geslaagd", stages.get("thesis_grading", {}).get("status") == "ok", stages.get("thesis_grading"))
    check("eindpakket gemaakt", stages.get("final_package", {}).get("status") == "ok", stages.get("final_package"))
    cost = report.get("cost_estimate") or {}
    check("kostenschatting in het verslag", (cost.get("total_usd") or 0) > 0, cost)
    # *_quality_loop zijn samenvattingen die run_pipeline zelf zet, geen checkpoint-stages.
    not_resumed = [n for n, i in resumed["stages"].items() if not i.get("resumed") and not n.endswith("_quality_loop")]
    check("hervatten: alle stages uit checkpoint", not not_resumed, not_resumed)
    check("hervatten: geen nieuwe LLM-aanroepen", len(fake_llm.CALLS) == calls_after_run,
          len(fake_llm.CALLS) - calls_after_run)
    check("hervatten: zelfde eindstatus", resumed.get("final_status") == report.get("final_status"),
          resumed.get("final_status"))
    check("hervatten: kost blijft volledig", (resumed.get("cost_estimate") or {}).get("total_usd") == cost.get("total_usd"),
          (resumed.get("cost_estimate") or {}).get("total_usd"))

    biggest = {}
    for c in fake_llm.CALLS:
        biggest[c["stage"]] = max(biggest.get(c["stage"], 0), c["prompt_tokens"])
    print("\n" + "=" * 80 + "\nDRY RUN -- RESULTAAT\n" + "=" * 80)
    print(f"{len(fake_llm.CALLS)} nep-LLM-aanroepen; grootste prompt per stage (geschatte tokens): {biggest}")
    print(f"Geschatte kost als het echt was: ${cost.get('total_usd')} (~€{cost.get('total_eur')}) "
          f"-- nep-antwoorden zijn korter dan echte, dus dit is een ondergrens")
    for name, ok, extra in checks:
        print(("OK   " if ok else "FAIL ") + name + ("" if ok else f"  -> {str(extra)[:400]}"))
    n_fail = sum(1 for _, ok, _ in checks if not ok)
    print("\n" + ("ALLES OK" if not n_fail else f"{n_fail} MISLUKT") + f"  (werkmap: {ws})")
    os.chdir(ROOT)
    if not args.keep and not n_fail:
        shutil.rmtree(ws, ignore_errors=True)
    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
