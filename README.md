# Autonomous research pipeline

Master's thesis project (Ghent University). Given only a computer-science research topic, an AI system
carries out a complete study on its own: a literature review, a small research programme of experiments run
in a sandbox, a written thesis, and a grade against the official UGent rubric. No human is involved during a
run.

```bash
python run_awake.py "Gradient-boosted trees versus neural networks on small tabular datasets"
```

A full run takes about 2–6 hours and costs about €6–9 in API calls.

## How it works

```
topic
 └─ 1. Literature review        outline → search arXiv + OpenAlex → select → verified extraction → chapter + evidence table
 └─ 2. Research programme       one research question, up to 3 planned sub-hypotheses
     └─ per experiment:
        3. Design               methodology spec, checked by a separate validator
        4. Execution            an agent writes, runs and monitors code in a Docker sandbox
        5. Judge + quality gate is the result faithful to the spec and a valid measurement? if not, retry (max 2 extra rounds)
        6. Research director    stop / next_planned / adapted / redesign, based on the real results
 └─ 7. Thesis writing           fact sheets per experiment → fixed section plans → automatic checks + repair
 └─ 8. Grading                  16 applicable criteria of the UGent master's thesis rubric
 └─ 9. Final package            outputs/final/<topic>_<timestamp>/
```

Design rules that hold throughout:

- **No p-hacking.** A rejected hypothesis is a valid result. Quality rounds and redesigns are triggered only
  by an unfaithful implementation or an invalid measurement, never by an unwanted outcome.
- **Grounding.** Quotes, key figures and numbers in the thesis are checked deterministically against their
  sources (PDF text, code, `output.json`). Anything that cannot be found is removed.
- **No single point of failure.** A failed literature review or a failed experiment does not stop the run;
  the thesis reports failures honestly.
- **Resumable.** Every finished stage writes a checkpoint, so a crash or interruption costs at most one stage.

## Repository layout

| Path | Contents |
|---|---|
| `run_pipeline.py` | Orchestrator: topic → graded thesis |
| `run_awake.py` | Runs `run_pipeline.py`, keeps Windows awake and logs to `outputs/runs/console_logs/` |
| `llm_providers.py` | Model per pipeline stage, provider clients, cost meter |
| `paths.py` | All output paths (everything goes under `outputs/`) |
| `pipeline/` | Literature review (outline, search, selection, extraction, chapter) |
| `research_design/` | Research programme, experiment design + validation, research director |
| `sandbox/` | Docker image and runner for executing generated code |
| `execution/` | Agent that implements and runs an experiment; convergence checks |
| `interpretation/` | Judge and quality gate |
| `thesis_writing/` | Fact sheets, section plans, writing checks, LaTeX project (UGent template) |
| `grading/` | Rubric and grading agent |
| `evaluation/` | Evaluation of the pipeline itself (E1–E5, see below) |
| `tests/` | Offline tests and a test bench for execution from fixed specs |
| `dry_run/` | Full pipeline with a fake LLM, no API cost |
| `outputs/` | Everything the pipeline generates |
| `docs/` | Architecture diagram, evaluation plan, planning, own thesis text, meeting notes |
| `archive/` | Superseded code, kept for reference |

## Setup (Windows)

1. Install **Python 3.12**, **Git** and the **Microsoft Visual C++ Redistributable x64** (needed by PyMuPDF).
2. Clone the repo and enable long paths in Git (some output filenames contain the full topic):
   ```bash
   git config core.longpaths true
   ```
3. Create the virtual environment and install the dependencies:
   ```bash
   python -m venv venv
   ```
   ```bash
   venv\Scripts\python.exe -m pip install -r requirements.txt
   ```
4. Install **Docker Desktop** and build the sandbox image (Python 3.11, pinned packages, CPU-only PyTorch,
   CIFAR-10 / MNIST / Fashion-MNIST preinstalled under `/datasets`):
   ```bash
   docker build -t research-sandbox -f sandbox/dockerfile sandbox/
   ```
5. Create a `.env` file in the root (never commit it):
   ```
   OPENAI_API_KEY=...      # needs access to gpt-5.3-codex
   OPENALEX_API_KEY=...    # free at openalex.org; without it the daily budget runs out after a few runs
   ```

## Running

```bash
python run_awake.py "<topic>"
```
```bash
python run_awake.py --resume <run_id>
```

Options: `--max-experiments N` (default 3) and `--skip-literature`. The run id is printed at the start.
Topics may not contain `: < > " | ? *` or a backslash and must be at most 140 characters (they end up in
filenames).

During a long run, keep the laptop plugged in with the lid open: `run_awake.py` prevents sleep from
inactivity, but not a closed lid or the power button.

**After resuming from an API outage**, check the checkpoints for a decision that was saved as a fallback
(`"fallback": true` in `research_director_after_<i>.json`): the pipeline stores it as a finished stage, so
it will not be redone on its own.

### Output

| Folder | Contents |
|---|---|
| `outputs/final/<topic>_<timestamp>/` | The deliverable: `thesis.md`, `thesis_latex.zip` (Overleaf-ready), `grading_report.md`, plots |
| `outputs/runs/` | One report per run (stages, timings, cost, director decisions); `checkpoints/` and `console_logs/` are not in Git |
| `outputs/literature/`, `research_design/`, `execution/`, `interpretation/`, `thesis/`, `grading/` | Detailed output of each stage (the full audit trail) |

### Models

In the evaluation configuration (`FORCE_SINGLE_MODEL_FOR_EVALUATION = True` in `llm_providers.py`), the
execution agent, the judge, the fact sheets and the writing checks run on `gpt-5.3-codex`. All other stages
run on `gpt-4o`. Other OpenAI-compatible providers (DeepSeek, Kimi, GLM) can be set per stage in
`STAGE_MODELS`.

## Tests and cheap checks

```bash
python tests/test_judge.py
```
Each `tests/test_*.py` runs offline without API calls; `test_bootstrap_sandbox.py` needs Docker.

| Command | What it does | Cost |
|---|---|---|
| `python dry_run/run_dry_run.py` | Whole pipeline with a fake LLM | free |
| `python pipeline/preview_selection.py "<topic>"` | Literature selection without extraction | ~€0.30 |
| `python tests/testbench/run_testbench.py --spec NAME` | Execution → judge → gate from a fixed spec | varies |
| `python thesis_writing/writing_bench.py <run_id>` | Rewrite the thesis of a finished run from its checkpoints | ~€1–2 |

## Evaluation

The architecture is frozen at tag `architecture-v1.1` and evaluated on eight topics from eight CS areas,
with thresholds fixed in advance. See [`docs/evaluation_plan.md`](docs/evaluation_plan.md) and
[`evaluation/README.md`](evaluation/README.md).

| | Question | Tool |
|---|---|---|
| E1 | Are the numbers and citations in the thesis traceable to their sources? | `evaluation/grounding_audit/` |
| E2 | Does the pipeline beat single-prompt baselines? | `evaluation/baseline_comparison/` |
| E3 | Does the quality gate agree with a human rater? | `evaluation/gate_agreement/` |
| E4 | Do the checks catch deliberately injected faults? | `tests/fault_injection/` (to build) |
| E5 | Completion rate, cost and wall-clock time per run | `evaluation/pipeline_metrics/` |

## Background

The reasoning behind each design choice, and the problems that led to it, is in the commit history and in
`docs/architecture/`. The module docstrings explain the details of each stage.
