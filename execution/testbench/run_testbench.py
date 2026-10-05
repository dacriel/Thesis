"""
Testbank voor het uitvoerings-deel van de pipeline: enkel codegeneratie ->
sandbox -> interpretatie -> kwaliteitspoort, vanaf een kant-en-klaar
experiment. GEEN literatuur, onderzoeksprogramma, ontwerp-validatie, thesis of
grading -- een test duurt zo enkele minuten tot een uur i.p.v. de hele pipeline.

Gebruikt exact dezelfde functies als de echte pipeline (run_pipeline.py's
kwaliteitslus, run_experiment_with_retries, interpret_results), enkel de
uitvoer wordt naar execution/testbench/runs/ omgeleid zodat de gewone
execution/ interpretation/ pipeline_runs-mappen schoon blijven.

Voorbeelden (vanuit de repo-root):
  python execution/testbench/run_testbench.py --list
  python execution/testbench/run_testbench.py --spec data_aug_h1_traditional
  python execution/testbench/run_testbench.py --spec kws_h1_int8_quantization --repeat 3
  python execution/testbench/run_testbench.py --spec imgcls_h2_quantization --rounds 2
  python execution/testbench/run_testbench.py --idea "Mixup improves test accuracy of a small CNN trained on 10% of MNIST" --topic "Mixup for small-data image classification"
"""
import argparse
import json
import os
import sys
import time
from datetime import datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(ROOT)
sys.path.insert(0, ROOT)

# --codegen-model moet VOOR de imports gelezen worden: execute_experiment.py leest
# CODEGEN_MODEL bij het laden (bv. gpt-5.3-codex -> Responses-API-pad).
for _i, _a in enumerate(sys.argv):
    if _a == "--codegen-model" and _i + 1 < len(sys.argv):
        os.environ["CODEGEN_MODEL"] = sys.argv[_i + 1]
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import run_pipeline as rp                                   # noqa: E402  (zet ook de sys.path voor de submodules)
from execute_experiment import classify_error               # noqa: E402
import execute_experiment as ee                              # noqa: E402
import interpret_results as ir                               # noqa: E402
from design_experiment import design_experiment              # noqa: E402

SPEC_DIR = os.path.join(ROOT, "execution", "testbench", "specs")
RUNS_DIR = os.path.join(ROOT, "execution", "testbench", "runs")


def preflight_docker():
    """Faalt snel en duidelijk als Docker of de sandbox-image ontbreekt, zodat er geen
    LLM-aanroepen verspild worden aan code die toch nergens kan draaien."""
    import subprocess
    try:
        r = subprocess.run(["docker", "image", "inspect", "research-sandbox"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=30)
    except FileNotFoundError:
        sys.exit("PREFLIGHT MISLUKT: 'docker' niet gevonden in PATH.")
    except subprocess.TimeoutExpired:
        sys.exit("PREFLIGHT MISLUKT: docker antwoordt niet (timeout) -- is Docker Desktop volledig opgestart?")
    if r.returncode != 0:
        err = (r.stderr or r.stdout or "").strip().splitlines()[-1:] or ["(geen details)"]
        sys.exit("PREFLIGHT MISLUKT: Docker daemon draait niet, of de image 'research-sandbox' ontbreekt.\n"
                 f"  {err[0]}\n  Start Docker Desktop en wacht tot hij 'running' toont, probeer dan opnieuw.")


def list_specs():
    names = sorted(f[:-5] for f in os.listdir(SPEC_DIR) if f.endswith(".json"))
    print("Beschikbare testcases (--spec NAAM):")
    for n in names:
        spec = json.load(open(os.path.join(SPEC_DIR, n + ".json"), encoding="utf-8"))
        hyp = (spec.get("hypothesis") or spec.get("research_question") or "")[:110]
        print(f"  {n:28s} {hyp}")


def load_spec(arg: str) -> dict:
    path = arg if os.path.isfile(arg) else os.path.join(SPEC_DIR, arg + ".json")
    if not os.path.isfile(path):
        sys.exit(f"Spec niet gevonden: {arg} (probeer --list)")
    return json.load(open(path, encoding="utf-8"))


def run_once(spec: dict, run_dir: str, rounds: int, network: bool) -> dict:
    """Eén volledige run van de uitvoerings-kwaliteitslus; geeft een samenvatting terug."""
    os.makedirs(run_dir, exist_ok=True)
    collected_exec_reports = []

    # Zelfde functies als de echte pipeline, enkel opslag omgeleid + elke
    # uitvoer-rapportage onderschept voor de samenvatting.
    orig_run = ee.run_experiment_with_retries

    def wrapped_run(*a, **kw):
        r = orig_run(*a, **kw)
        collected_exec_reports.append(r)
        return r

    rp.run_experiment_with_retries = wrapped_run
    rp.save_execution_report = lambda r: ee.save_execution_report(r, folder=run_dir)
    rp.save_interpretation = lambda topic, r, i: ir.save_interpretation(topic, r, i, folder=run_dir)

    report = {"stages": {}}
    t0 = time.time()
    exec_report, interpretation, quality_log = rp._run_execution_and_interpretation_with_quality_loop(
        report, spec["topic"], spec,
        allow_network=network, max_quality_rounds=rounds,
    )
    duration = round(time.time() - t0, 1)

    rounds_summary = []
    for i, er in enumerate(collected_exec_reports):
        q = quality_log[i] if i < len(quality_log) else {}
        rounds_summary.append({
            "round": i,
            "execution_success": er["success"],
            "attempts_used": er["attempts_made"],
            "attempt_errors": [
                None if a["success"] else classify_error(a["stderr"], a.get("killed", False))
                for a in er["attempts_log"]
            ],
            "duration_seconds": er["duration_seconds"],
            "dataset_found": bool(er.get("data_resource")),
            "codegen_model": er.get("codegen_model"),
            "agent_tool_calls": er.get("agent_tool_calls"),
            "auto_fixes": sorted({fx.split(":")[0] for a in er["attempts_log"] for fx in (a.get("auto_fixes") or [])}),
            "deviations_reported": (len((er.get("final_output") or {}).get("deviations") or [])
                                    if isinstance(er.get("final_output"), dict) else None),
            "fidelity": q.get("fidelity"),
            "verdict": q.get("hypothesis_verdict"),
            "gate_passed": (q.get("fidelity") == "volledig" and q.get("hypothesis_verdict") != "niet_conclusief"),
        })

    summary = {
        "spec_topic": spec["topic"],
        "hypothesis": spec.get("hypothesis"),
        "settings": {"quality_rounds_extra": rounds, "network": network},
        "rounds": rounds_summary,
        "gate_passed": any(r["gate_passed"] for r in rounds_summary),
        "any_execution_success": any(r["execution_success"] for r in rounds_summary),
        "total_duration_seconds": duration,
        "generated_at": datetime.now().isoformat(),
    }
    with open(os.path.join(run_dir, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    return summary


def print_summary(label: str, s: dict):
    print("\n" + "-" * 78)
    print(f"RESULTAAT {label}  ({s['total_duration_seconds']}s)")
    for r in s["rounds"]:
        errs = ", ".join(e or "ok" for e in r["attempt_errors"])
        extra = f" | auto-fix={','.join(r['auto_fixes'])}" if r.get("auto_fixes") else ""
        dev = f" | deviations={r['deviations_reported']}" if r.get("deviations_reported") is not None else ""
        print(f"  ronde {r['round']}: uitvoering={'OK' if r['execution_success'] else 'MISLUKT'} "
              f"| pogingen={r['attempts_used']} [{errs}]{extra}{dev} "
              f"| fidelity={r['fidelity']} | verdict={r['verdict']} "
              f"| gate={'GEHAALD' if r['gate_passed'] else 'niet gehaald'}")
    print(f"  => kwaliteitspoort: {'GEHAALD' if s['gate_passed'] else 'NIET gehaald'}")
    print("-" * 78)


def main():
    ap = argparse.ArgumentParser(description="Testbank: codegeneratie + sandbox + interpretatie + kwaliteitspoort.")
    ap.add_argument("--list", action="store_true", help="toon beschikbare testcases")
    ap.add_argument("--spec", help="naam van een testcase in specs/ of pad naar een spec-JSON")
    ap.add_argument("--idea", help="vrije hypothese/experiment-idee; 1 LLM-aanroep maakt er een spec van (geen validatielus)")
    ap.add_argument("--topic", help="onderwerp bij --idea (standaard: begin van het idee)")
    ap.add_argument("--rounds", type=int, default=0, help="EXTRA kwaliteitsrondes na de eerste (standaard 0; de pipeline gebruikt 2)")
    ap.add_argument("--no-network", action="store_true")
    ap.add_argument("--repeat", type=int, default=1, help="aantal onafhankelijke runs (voor een slaagpercentage)")
    ap.add_argument("--codegen-model", help="override van het codegeneratie-model (OpenAI), bv. gpt-5.3-codex; wordt vóór de imports gelezen")
    args = ap.parse_args()

    if args.list:
        return list_specs()
    if not args.spec and not args.idea:
        ap.error("geef --spec NAAM of --idea \"...\" (of --list)")

    preflight_docker()

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    base_dir = os.path.join(RUNS_DIR, stamp)
    os.makedirs(base_dir, exist_ok=True)

    if args.idea:
        topic = args.topic or args.idea[:80]
        print(f"Spec genereren uit idee (1 aanroep, geen validatie)...")
        spec = design_experiment(topic, args.idea)
        with open(os.path.join(base_dir, "generated_spec.json"), "w", encoding="utf-8") as f:
            json.dump(spec, f, ensure_ascii=False, indent=2)
        print(f"Spec bewaard: {os.path.join(base_dir, 'generated_spec.json')} "
              f"(kopieer naar execution/testbench/specs/ om er een vaste testcase van te maken)")
    else:
        spec = load_spec(args.spec)

    print(f"\nTestcase: {spec['topic']}\nHypothese: {spec.get('hypothesis') or spec.get('research_question')}\n")

    summaries = []
    for i in range(args.repeat):
        run_dir = os.path.join(base_dir, f"run_{i + 1}")
        s = run_once(spec, run_dir, args.rounds, not args.no_network)
        print_summary(f"run {i + 1}/{args.repeat}", s)
        summaries.append(s)

    if args.repeat > 1:
        n = len(summaries)
        gate = sum(s["gate_passed"] for s in summaries)
        ok = sum(s["any_execution_success"] for s in summaries)
        avg = round(sum(s["total_duration_seconds"] for s in summaries) / n, 1)
        print(f"\nTOTAAL over {n} runs: kwaliteitspoort {gate}/{n}, uitvoering geslaagd {ok}/{n}, gem. duur {avg}s")
    print(f"\nAlle details: {base_dir}")


if __name__ == "__main__":
    main()
